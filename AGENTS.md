# Sayak Yedige personal portfolio

Scope: TSIS #01, a truthful four-language static portfolio, hosted on InfinityFree.
Keep English, Kazakh (kk), Russian and Georgian (ka) complete and structurally consistent.
No fabricated credentials, teacher approvals, test participants or deployment evidence.
No private identifiers, date of birth, grades, secrets, trackers, external fonts or dependencies.

Commands:
- `python3 scripts/build.py` generates `site/*.html` from content.
- `python3 -m http.server 3000 --directory site` previews the website.
- `node --test tests/*.test.cjs` runs automated checks.
- `python3 scripts/check.py` checks the generated HTML and translations.

Conventions: semantic HTML; local SVG illustrations; CSS custom properties; progressive enhancement;
no untrusted innerHTML; accessible native controls; visible focus; reduced-motion support.
Acceptance: all requirements in docs/requirements.json; every AC maps to a recorded test.
Upload only the contents of site/ to InfinityFree htdocs. Never upload docs or Git metadata.
