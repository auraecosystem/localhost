go mod init lmlm-diagnostic

go get google.golang.org/adk/v2
go get google.golang.org/genai

go mod tidy
vale --output=templates/vale-github.tmpl .
