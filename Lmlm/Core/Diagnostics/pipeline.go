
package diagnostics

import "context"

type Analyzer interface {
    Analyze(context.Context, Diagnostic) (AnalysisResult, error)
}

type AnalysisResult struct {
    Explanation string   `json:"explanation"`
    Suggestions []string `json:"suggestions"`
}

type Pipeline struct {
    Policy   Policy
    Analyzer Analyzer
}

type EnrichedDiagnostic struct {
    Diagnostic
    Analysis *AnalysisResult `json:"analysis,omitempty"`
}

func (p *Pipeline) Process(
    ctx context.Context,
    input []Diagnostic,
) ([]EnrichedDiagnostic, error) {

    results := make([]EnrichedDiagnostic, 0, len(input))

    for _, d := range input {
        if err := ctx.Err(); err != nil {
            return nil, err
        }

        if !p.Policy.Allows(d) {
            continue
        }

        result := EnrichedDiagnostic{
            Diagnostic: d,
        }

        if p.Analyzer != nil {
            analysis, err := p.Analyzer.Analyze(ctx, d)
            if err != nil {
                return nil, err
            }

            result.Analysis = &analysis
        }

        results = append(results, result)
    }

    return results, nil
}
