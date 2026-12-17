import re, sys, pathlib
docs = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2]); commit, cdate = sys.argv[3], sys.argv[4]
order = ["index.md","introduction.md","ranking-criteria.md","methodology-and-data.md","top-10-2025.md",
 "1-improper-offboarding.md","2-secret-leakage.md","3-vulnerable-third-party-nhi.md","4-insecure-authentication.md",
 "5-overprivileged-nhi.md","6-insecure-cloud-deployment-configurations.md","7-long-lived-secrets.md",
 "8-environment-isolation.md","9-nhi-reuse.md","10-human-use-of-nhi.md","detection-resources.md","release-notes.md"]
def slug(h):
    s = h.strip().lower(); s = re.sub(r"[^\w\- ]", "", s); return s.replace(" ", "-")
texts = {f: (docs/f).read_text(encoding="utf-8").replace("\r\n","\n").strip()+"\n" for f in order}
ids = {f: slug(re.search(r"^# (.+)$", t, re.M).group(1)) for f, t in texts.items()}
ids["table-of-contents.md"] = "table-of-contents"
def fix(t):
    t = t.replace("](../CONTRIBUTING.md)", "](https://github.com/OWASP/www-project-non-human-identities-top-10/blob/main/CONTRIBUTING.md)")
    return re.sub(r"\]\((?:\./)?([\w\-]+\.md)\)", lambda m: f"](#{ids[m.group(1)]})" if m.group(1) in ids else m.group(0), t)
toc = "# Table of Contents\n\n" + "\n".join(f"* [{re.search(r'^# (.+)$', texts[f], re.M).group(1).strip()}](#{ids[f]})" for f in order[1:]) + "\n"
header = f"""---
title: "OWASP Non-Human Identities Top 10 - 2025"
subtitle: "Offline copy of the OWASP NHI Top 10 project documentation"
source: "https://owasp.org/www-project-non-human-identities-top-10/2025/"
repository: "https://github.com/OWASP/www-project-non-human-identities-top-10"
commit: "{commit}"
commit_date: "{cdate}"
license: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)"
---

"""
parts = [fix(texts["index.md"]), toc] + [fix(texts[f]) for f in order[1:]]
out.write_text(header + "\n\n".join(parts), encoding="utf-8")
print("ids:", ids)
