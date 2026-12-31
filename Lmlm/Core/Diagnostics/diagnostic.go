
package diagnostics

import "time"

type Severity string

const (
    SeverityError   Severity = "error"
    SeverityWarning Severity = "warning"
    SeverityNotice  Severity = "notice"
)

type Diagnostic struct {
    ID          string    `json:"id"`
    Source      string    `json:"source"`
    File        string    `json:"file"`
    Line        int       `json:"line"`
    Column      int       `json:"column"`
    Rule        string    `json:"rule"`
    Severity    Severity  `json:"severity"`
    Message     string    `json:"message"`
    Suggestion  string    `json:"suggestion,omitempty"`
    Agent       string    `json:"agent,omitempty"`
    Environment string    `json:"environment,omitempty"`
    Timestamp   time.Time `json:"timestamp"`
}

type Report struct {
    Diagnostics []Diagnostic `json:"diagnostics"`
    Summary     Summary      `json:"summary"`
}

type Summary struct {
    Total    int `json:"total"`
    Errors   int `json:"errors"`
    Warnings int `json:"warnings"`
    Notices  int `json:"notices"`
}
