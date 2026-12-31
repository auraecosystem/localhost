funcMap := template.FuncMap{
    "hasPrefix": strings.HasPrefix,
    "upper":     strings.ToUpper,
    "quote":     strconv.Quote,
}

tmpl, err := template.New("diagnostics").
    Funcs(funcMap).
    ParseFiles("templates/lmlm-agents-diagnostics.tmpl")
if err != nil {
    return err
}
