{{- /* Markdown copy of a page, served at <page>/index.md and advertised via <link rel="alternate" type="text/markdown">. */ -}}
{{- $description := .Description | default (.Summary | plainify | htmlUnescape) | replaceRE `\s+` " " | truncate 300 -}}
# {{ .Title }}
{{ with $description }}
> {{ . }}
{{ end }}
- Canonical URL: {{ .Permalink }}
- Author: {{ .Site.Params.author }}
{{- if not .Date.IsZero }}
- Published: {{ .Date.Format "2006-01-02" }}
{{- end }}
{{- if not .Lastmod.IsZero }}
- Updated: {{ .Lastmod.Format "2006-01-02" }}
{{- end }}
{{- with .Params.tags }}
- Tags: {{ delimit . ", " }}
{{- end }}
{{- with .Params.external_url }}
- Originally published at: {{ . }}
{{- end }}
- Site index for agents: {{ "llms.txt" | absURL }}

---

{{ .RawContent }}
