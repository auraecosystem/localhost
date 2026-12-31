
package diagnosticagent

import (
    "context"

    "lmlm/Core/Diagnostics"
)

type Analysis struct {
    Explanation string   `json:"explanation"`
    Suggestions []string `json:"suggestions"`
    Confidence  float64  `json:"confidence"`
}

type Model interface {
    Generate(
        ctx context.Context,
        prompt string,
    ) (string, error)
}

type Agent struct {
    Model Model
}

func (a *Agent) Analyze(
    ctx context.Context,
    d diagnostics.Diagnostic,
) (Analysis, error) {

    prompt := `You are the LMLM Diagnostic Agent.

Analyze this software diagnostic.

File: ` + d.File + `
Line: ` + formatInt(d.Line) + `
Column: ` + formatInt(d.Column) + `
Rule: ` + d.Rule + `
Severity: ` + string(d.Severity) + `
Message: ` + d.Message + `

Explain the violation and propose a safe correction.
Do not claim that a correction has been applied.
`

    result, err := a.Model.Generate(ctx, prompt)
    if err != nil {
        return Analysis{}, err
    }

    return Analysis{
        Explanation: result,
        Suggestions: []string{},
        Confidence:  0,
    }, nil
}
