{{- /* Markdown copy of a page, served at <page>/index.md and advertised via <link rel="alternate" type="text/markdown">. */ -}}
{{- $description := .Description | default (.Summary | plainify | htmlUnescape) | replaceRE `\s+` " " | replaceRE `^\s*Table of Contents\s*` "" | truncate 300 -}}
# {{ .Title }}
{{ with $description }}
> {{ . }}
{{ end }}
- Canonical URL: {{ .Permalink }}
- Author: {{ .Site.Params.author }}
{{- if not .Date.IsZero }}
- Published: {{ .Date.Format "2006-01-02" }}
{{- end }}
{{- if and (not .Lastmod.IsZero) (ne (.Lastmod.Format "2006-01-02") (.Date.Format "2006-01-02")) }}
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

{{- /*
    The source Markdown with Hugo shortcodes resolved so the copy stands alone:
    ref/relref become absolute URLs, highlight blocks become fenced code, the toc marker is dropped.
*/ -}}
{{- $body := .RawContent -}}
{{- range (findRE `\{\{<\s*(rel)?ref\s+"[^"]+"\s*>\}\}` $body) -}}
    {{- $body = replace $body . (ref $ (replaceRE `^.*"([^"]+)".*$` "$1" .)) -}}
{{- end -}}
{{- $body = replaceRE `\{\{<\s*highlight\s+(\w+)[^>]*>\}\}` "```$1" $body -}}
{{- $body = replaceRE `\{\{<\s*/\s*highlight\s*>\}\}` "```" $body -}}
{{- $body = replaceRE `\{\{<\s*toc\s*>\}\}\s*` "" $body }}
{{ $body }}
