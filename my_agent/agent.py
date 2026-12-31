from datetime import datetime, timedelta, timezone
from sqlalchemy import select
from app.models import EmailRecord, AuditEvent, FollowUp
from app.schemas import NormalizedEmail
from app.llm.client import LMLMClient
from app.services.memory import retrieve_memory, update_memory
from app.services.policy import decide_auto_send

class EmailAgent:
    def __init__(self, providers: dict):
        self.llm = LMLMClient()
        self.providers = providers

    async def process(self, db, incoming: NormalizedEmail):
        existing = db.scalar(select(EmailRecord).where(
            EmailRecord.provider == incoming.provider,
            EmailRecord.provider_message_id == incoming.provider_message_id
        ))
        if existing and existing.status in {"sent", "review", "processed", "dry_run"}:
            return existing
        record = existing or EmailRecord(
            provider=incoming.provider, provider_message_id=incoming.provider_message_id,
            thread_id=incoming.thread_id, sender=incoming.sender,
            recipient=incoming.recipient, subject=incoming.subject, body_text=incoming.body_text
        )
        if not existing:
            db.add(record)
            db.flush()

        memory = retrieve_memory(db, incoming.sender, incoming.thread_id)
        analysis = await self.llm.analyze(incoming, memory)
        record.category = analysis.category
        record.priority = analysis.priority
        record.summary = analysis.summary
        record.suspicious = analysis.suspicious
        record.confidence = analysis.confidence
        record.reply_text = analysis.reply_text

        should_send, reason = decide_auto_send(analysis, incoming)
        provider = self.providers.get(incoming.provider)
        if should_send and provider:
            reply_id = await provider.send_reply(incoming, analysis.reply_text)
            record.provider_reply_id = reply_id
            record.status = "sent"
            event = "reply_sent"
        else:
            record.status = "review" if reason != "dry_run_mode" else "dry_run"
            event = "reply_not_sent"

        update_memory(db, incoming.sender, incoming.thread_id, incoming, analysis)
        if analysis.follow_up_hours:
            db.add(FollowUp(
                email_id=record.id,
                due_at=datetime.now(timezone.utc) + timedelta(hours=analysis.follow_up_hours),
                instruction="Re-fetch the thread and check for a response before drafting a follow-up."
            ))
        db.add(AuditEvent(email_id=record.id, event=event, detail={"reason": reason}))
        db.commit()
        db.refresh(record)
        return record
