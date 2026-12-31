package diagnostics

func BuildReport(
    input []EnrichedDiagnostic,
) Report {

    report := Report{
        Diagnostics: make([]Diagnostic, 0, len(input)),
    }

    for _, item := range input {
        report.Diagnostics = append(
            report.Diagnostics,
            item.Diagnostic,
        )

        report.Summary.Total++

        switch item.Severity {
        case SeverityError:
            report.Summary.Errors++
        case SeverityWarning:
            report.Summary.Warnings++
        case SeverityNotice:
            report.Summary.Notices++
        }
    }

    return report
}
