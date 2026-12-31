from typing import Protocol, AsyncIterator

class InferenceBackend(Protocol):
    async def generate(
        self,
        prompt: str,
        model: str,
        **options
    ) -> str:
        ...

    async def stream(
        self,
        prompt: str,
        model: str,
        **options
    ) -> AsyncIterator[str]:
        ...
