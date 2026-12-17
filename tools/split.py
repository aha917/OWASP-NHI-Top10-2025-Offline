import re, sys, pathlib
docs = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2]); commit, cdate = sys.argv[3], sys.argv[4]
out.mkdir(parents=True, exist_ok=True)
for f in sorted(docs.glob("[0-9]*-*.md"), key=lambda p: int(p.name.split("-")[0])):
    t = f.read_text(encoding="utf-8").replace("\r\n", "\n").strip() + "\n"
    title = re.search(r"^# (.+)$", t, re.M).group(1).strip()
    n = int(f.name.split("-")[0])
    hdr = f'''---
title: "{title}"
risk_id: "NHI{n}:2025"
rank: {n}
framework: "OWASP Non-Human Identities Top 10 - 2025"
source: "https://owasp.org/www-project-non-human-identities-top-10/2025/{f.stem}/"
repository: "https://github.com/OWASP/www-project-non-human-identities-top-10"
commit: "{commit}"
commit_date: "{cdate}"
license: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)"
---

'''
    name = f"NHI{n:02d}-{f.stem.split('-',1)[1]}.md"
    (out / name).write_text(hdr + t, encoding="utf-8")
    print(name, "|", title)
