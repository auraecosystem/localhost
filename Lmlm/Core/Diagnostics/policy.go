
package diagnostics

import "strings"

type Policy struct {
    IncludeReadability bool
    IgnoreFirstPosition bool
    IncludeErrors       bool
    IncludeWarnings     bool
    IncludeNotices      bool
}

func DefaultPolicy() Policy {
    return Policy{
        IncludeReadability: false,
        IgnoreFirstPosition: true,
        IncludeErrors: true,
        IncludeWarnings: true,
        IncludeNotices: true,
    }
}

func (p Policy) Allows(d Diagnostic) bool {
    if !p.IncludeReadability &&
        strings.HasPrefix(d.Rule, "Readability") {
        return false
    }

    if p.IgnoreFirstPosition &&
        d.Line == 1 && d.Column == 1 {
        return false
    }

    switch d.Severity {
    case SeverityError:
        return p.IncludeErrors
    case SeverityWarning:
        return p.IncludeWarnings
    case SeverityNotice:
        return p.IncludeNotices
    default:
        return false
    }
}
