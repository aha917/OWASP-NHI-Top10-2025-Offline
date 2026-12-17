# OWASP Non-Human Identities Top 10 – 2025 (offline copy)

An offline copy of the [OWASP Non-Human Identities (NHI) Top 10 – 2025](https://owasp.org/www-project-non-human-identities-top-10/), packaged for offline reading and for retrieval-augmented generation (RAG) pipelines.

> **This is not an official OWASP release.** All content is © the OWASP NHI Top 10 project and its contributors, licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The authoritative version is the [official project site](https://owasp.org/www-project-non-human-identities-top-10/) and [repository](https://github.com/OWASP/www-project-non-human-identities-top-10).

**Source version:** upstream commit [`16f8b79`](https://github.com/OWASP/www-project-non-human-identities-top-10/commit/16f8b79394662c6467eb7a1907b6af7e209b1fd9) (2026-07-02). The text is unchanged; only internal links were rewritten to point within the merged document, and metadata front matter was added.

## Contents

| Path | Description |
|---|---|
| `OWASP-NHI-Top10-2025.md` | The whole project merged into one Markdown file, in site navigation order, one `#` heading per page |
| `OWASP-NHI-Top10-2025.pdf` | The same content as a formatted A4 PDF |
| `per-risk/NHI01-…` – `NHI10-…` | One Markdown file per risk, each with YAML front matter (`risk_id`, `rank`, `source`, `commit`, `license`, …) |
| `tools/` | Scripts used to generate the files |

## Regenerating

```sh
git clone --depth 1 https://github.com/OWASP/www-project-non-human-identities-top-10 upstream
C=$(git -C upstream log -1 --format=%H); D=$(git -C upstream log -1 --format=%cs)
python3 tools/build.py upstream/2025/docs OWASP-NHI-Top10-2025.md "$C" "$D"
python3 tools/split.py upstream/2025/docs per-risk "$C" "$D"
pandoc OWASP-NHI-Top10-2025.md -f gfm+yaml_metadata_block -t html5 -s -c tools/style.css -o /tmp/nhi.html
weasyprint /tmp/nhi.html OWASP-NHI-Top10-2025.pdf
```

Requires Python 3, [pandoc](https://pandoc.org/) and [WeasyPrint](https://weasyprint.org/).

## License

Content: [CC BY-SA 4.0](LICENSE.md), © OWASP NHI Top 10 project contributors. This adapted copy is shared under the same license.
