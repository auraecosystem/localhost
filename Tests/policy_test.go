
package diagnostics

import "testing"

func TestDiagnosticPolicy(t *testing.T) {
    policy := DefaultPolicy()

    tests := []struct {
        name string
        item Diagnostic
        want bool
    }{
        {
            name: "accept error",
            item: Diagnostic{
                Line: 5,
                Column: 2,
                Rule: "Microsoft.Acronyms",
                Severity: SeverityError,
            },
            want: true,
        },
        {
            name: "ignore readability",
            item: Diagnostic{
                Line: 5,
                Column: 2,
                Rule: "Readability.SomeRule",
                Severity: SeverityWarning,
            },
            want: false,
        },
        {
            name: "ignore synthetic position",
            item: Diagnostic{
                Line: 1,
                Column: 1,
                Rule: "Microsoft.SomeRule",
                Severity: SeverityWarning,
            },
            want: false,
        },
        {
            name: "accept warning",
            item: Diagnostic{
                Line: 8,
                Column: 3,
                Rule: "Microsoft.SomeRule",
                Severity: SeverityWarning,
            },
            want: true,
        },
    }

    for _, tt := range tests {
        t.Run(tt.name, func(t *testing.T) {
            if got := policy.Allows(tt.item); got != tt.want {
                t.Fatalf("Allows() = %v, want %v", got, tt.want)
            }
        })
    }
}
