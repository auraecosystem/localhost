package main

import (
	"context"
	"log"
	"os"

	"google.golang.org/adk/v2/agent"
	"google.golang.org/adk/v2/agent/llmagent"
	"google.golang.org/adk/v2/cmd/launcher"
	"google.golang.org/adk/v2/cmd/launcher/full"
	"google.golang.org/adk/v2/model/gemini"
	"google.golang.org/genai"
)

func main() {
	ctx := context.Background()

	apiKey := os.Getenv("GOOGLE_API_KEY")
	if apiKey == "" {
		log.Fatal("GOOGLE_API_KEY is required for the Gemini backend")
	}

	model, err := gemini.NewModel(
		ctx,
		"gemini-flash-latest",
		&genai.ClientConfig{
			APIKey: apiKey,
		},
	)
	if err != nil {
		log.Fatalf("Failed to create model: %v", err)
	}

	diagnosticAgent, err := llmagent.New(llmagent.Config{
		Name:  "lmlm_diagnostic_agent",
		Model: model,

		Description: "Analyzes Vale, compiler, and development diagnostics and proposes verified corrections.",

		Instruction: `
You are the LMLM Diagnostic Agent.

Your responsibilities:

1. Analyze software and documentation diagnostics.
2. Identify the source of each reported problem.
3. Explain the diagnostic and its severity.
4. Suggest minimal, safe corrections.
5. Preserve existing project functionality.
6. Distinguish verified facts from assumptions.
7. Never claim a fix was applied without execution evidence.
8. Never modify external repositories or services.
9. Prefer local execution and offline-compatible workflows.
10. Return structured, actionable diagnostic reports.

For every diagnostic, identify:
- File
- Line
- Column
- Rule
- Severity
- Explanation
- Recommended correction
- Verification procedure

Do not invent source-code context that was not supplied.
`,

	})
	if err != nil {
		log.Fatalf("Failed to create diagnostic agent: %v", err)
	}

	config := &launcher.Config{
		AgentLoader: agent.NewSingleLoader(diagnosticAgent),
	}

	l := full.NewLauncher()

	if err := l.Execute(ctx, config, os.Args[1:]); err != nil {
		log.Fatalf(
			"Run failed: %v\n\n%s",
			err,
			l.CommandLineSyntax(),
		)
	}
}
