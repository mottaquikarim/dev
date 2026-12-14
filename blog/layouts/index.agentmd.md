{{- /* Markdown copy of the homepage, served at /dev/index.md. */ -}}
# {{ .Site.Title }}

> {{ .Site.Params.description }} The personal engineering blog of {{ .Site.Params.author }}, {{ .Site.Params.jobTitle }} at {{ .Site.Params.employer }}.

{{ .RawContent }}

- Canonical URL: {{ .Permalink }}
- Site index for agents: {{ "llms.txt" | absURL }}
- Sitemap: {{ "sitemap.xml" | absURL }}
- About: {{ "about/" | absURL }}
- Press, talks and OEIS contributions: {{ "press/" | absURL }}
- Contact: {{ .Site.Params.contactURL }}
- Privacy: {{ .Site.Params.privacyURL }}

## Writing

Each link points to the Markdown copy of the post.
{{ $standalonePosts := where (where (where .Site.RegularPages "Type" "posts") "Params.digest" nil) "Params.unlisted" nil }}
{{- $digests := where (where .Site.RegularPages "Type" "digests") "Params.unlisted" nil }}
{{- $fieldguides := where (where .Site.RegularPages "Type" "fieldguides") "Params.unlisted" nil }}
{{- $entries := $standalonePosts | union $digests | union $fieldguides }}
{{- range ($entries.GroupByDate "2006") }}

### {{ .Key }}
{{ range .Pages }}
- [{{ .Title }}]({{ with .OutputFormats.Get "agentmd" }}{{ .Permalink }}{{ end }}) ({{ .Date.Format "2006-01-02" }})
{{- end }}
{{- end }}
