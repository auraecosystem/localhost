{{- /*
===============================================================================
 LMLM AGENT DIAGNOSTICS — LOCAL TEMPLATE
===============================================================================

 Engine       : Vale
 Runtime      : Go text/template
 Environment  : Localhost / Offline-first
 Integration  : LMLM Built-in Agent Runtime

 FEATURES
   - Configurable diagnostic filtering
   - Severity selection
   - Readability suppression
   - First-position filtering
   - File and source location reporting
   - Agent attribution
   - Rule identification
   - Compact and verbose output
   - GitHub Actions annotation mode
   - Diagnostic counts when supplied by the host

===============================================================================
*/ -}}

{{- /* ============================================================
   CONFIGURATION
   Change these values to customize local diagnostic rendering.
============================================================ */ -}}

{{- $output := "local" -}}
{{- /* Supported here: local, github */ -}}

{{- $verbosity := "normal" -}}
{{- /* Supported: compact, normal, verbose */ -}}

{{- $showFile := true -}}
{{- $showLocation := true -}}
{{- $showRule := true -}}
{{- $showMessage := true -}}
{{- $showSeverity := true -}}
{{- $showSource := true -}}
{{- $showAgent := true -}}
{{- $showEnvironment := true -}}
{{- $showSuggestions := true -}}

{{- $includeReadability := false -}}
{{- $ignoreFirstPosition := true -}}

{{- $includeErrors := true -}}
{{- $includeWarnings := true -}}
{{- $includeNotices := true -}}

{{- $agent := "lmlm-diagnostic-agent" -}}
{{- $environment := "localhost" -}}
{{- $source := "vale" -}}

{{- /* ============================================================
   DIAGNOSTIC PROCESSING
============================================================ */ -}}

{{- range .Files }}
  {{- $file := .Path }}

  {{- range .Alerts }}

    {{- $line := .Line -}}
    {{- $check := .Check -}}
    {{- $severity := .Severity -}}
    {{- $message := .Message -}}

    {{- $col := 1 -}}
    {{- if .Span -}}
      {{- $col = index .Span 0 -}}
    {{- end -}}

    {{- /* Normalize severity */ -}}
    {{- $level := "notice" -}}

    {{- if eq $severity "error" -}}
      {{- $level = "error" -}}
    {{- else if eq $severity "warning" -}}
      {{- $level = "warning" -}}
    {{- end -}}

    {{- /* Readability filtering */ -}}
    {{- $readabilityAllowed := true -}}
    {{- if and (not $includeReadability) (hasPrefix $check "Readability") -}}
      {{- $readabilityAllowed = false -}}
    {{- end -}}

    {{- /* First-position filtering */ -}}
    {{- $positionAllowed := true -}}
    {{- if and $ignoreFirstPosition (and (eq $line 1) (eq $col 1)) -}}
      {{- $positionAllowed = false -}}
    {{- end -}}

    {{- /* Severity filtering */ -}}
    {{- $severityAllowed := false -}}

    {{- if and (eq $level "error") $includeErrors -}}
      {{- $severityAllowed = true -}}
    {{- else if and (eq $level "warning") $includeWarnings -}}
      {{- $severityAllowed = true -}}
    {{- else if and (eq $level "notice") $includeNotices -}}
      {{- $severityAllowed = true -}}
    {{- end -}}

    {{- /* Final inclusion decision */ -}}
    {{- if and $readabilityAllowed (and $positionAllowed $severityAllowed) -}}

      {{- if eq $output "github" -}}

        {{- /* GitHub Actions annotations */ -}}
        {{- $title := $check | quote -}}

        {{- if eq $level "error" -}}
::error file={{ $file }},line={{ $line }},col={{ $col }},title={{ $title }}::{{ $message }}
        {{- else if eq $level "warning" -}}
::warning file={{ $file }},line={{ $line }},col={{ $col }},title={{ $title }}::{{ $message }}
        {{- else -}}
::notice file={{ $file }},line={{ $line }},col={{ $col }},title={{ $title }}::{{ $message }}
        {{- end -}}

      {{- else -}}

        {{- /* Local diagnostic renderer */ -}}

        {{- if eq $verbosity "compact" -}}

{{ $level }} | {{ $file }}:{{ $line }}:{{ $col }} | {{ $check }}

        {{- else -}}

{{ if $showSeverity }}[{{ $level }}] {{ end }}{{ if $showFile }}{{ $file }}{{ end }}{{ if $showLocation }}:{{ $line }}:{{ $col }}{{ end }}

          {{- if $showSource }}
  Source: {{ $source }}
          {{- end }}

          {{- if $showRule }}
  Rule: {{ $check }}
          {{- end }}

          {{- if $showAgent }}
  Agent: {{ $agent }}
          {{- end }}

          {{- if $showEnvironment }}
  Environment: {{ $environment }}
          {{- end }}

          {{- if $showMessage }}
  Message: {{ $message }}
          {{- end }}

          {{- if eq $verbosity "verbose" }}

  Diagnostic Type: {{ $level }}
  File: {{ $file }}
  Line: {{ $line }}
  Column: {{ $col }}
  Rule Identifier: {{ $check }}
  Processing Engine: Vale
  Runtime: LMLM Local Agent

          {{- end }}

        {{- end }}

      {{- end }}

    {{- end }}

  {{- end }}
{{- end }}
