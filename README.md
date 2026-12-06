# Sayak Yedige | Personal portfolio

Original TSIS #01 project. Four complete static versions: English, Kazakh, Russian, Georgian.
No build dependencies, backend, database or account system. Python 3 and Node.js are used only for generation and checks.

## Run
```sh
python3 scripts/build.py
python3 -m http.server 3000 --directory site
```
Open http://localhost:3000. Node checks: `node --test tests/*.test.cjs`.
Content is in `content/translations.json`; presentation is `site/assets/style.css`;
enhancement is `site/assets/app.js`; the HTML generator is `scripts/build.py`.

## Deployment
Use a free InfinityFree account and subdomain. Upload the contents of `site/` into `htdocs/`.
Keep `.htaccess`, index.html, en.html, kk.html, ru.html, ka.html and assets together.
Issue and install the free SSL certificate, then verify HTTPS before enabling redirects.
See `docs/deployment.md`. Do not buy hosting, a domain, or an AI subscription.

## Submission
`01_Report.pdf`, this complete `02_Source/` repository, `03_AI_Evidence.pdf`, `04_Demo.txt`.
Evidence records distinguish executed checks from outstanding external checks.
The source includes its own `.git/` history; `git log --oneline` shows the iterations.

## Public release

https://sayak-yedige.freedev.app/

Published and verified in Chrome on 6 December 2026. The hosted receipt records
four locales at actual widths of 360, 390, 768 and 1440 CSS pixels, category
filters, language section retention, mobile-menu behavior and custom 404 recovery.
See `evidence/hosted-browser.json`, `docs/traceability.csv` and hosted screenshots.
The verbatim first generation prompt, independent Safari verification and complete
accessibility/response-header audits remain documented limitations.

## Rebuild the documents (macOS)
```sh
python3 scripts/package_report.py
swift scripts/render_pdf.swift ../build/report.json ../01_Report.pdf
swift scripts/render_pdf.swift ../build/ai.json ../03_AI_Evidence.pdf
```
The document generator reads the actual current Git commit. Run it after committing
source changes. Generated PDFs and the demo file are outside this source repository.
`evidence/launch.json` is an ignored generated manifest, not independent proof of deployment.
When the hosted-browser receipt exists, the generator includes the verified public
launch and final reflection. It retains the exact initial-prompt and audit limitations.

## Attribution
Original code and geometric SVG artwork prepared for Sayak with OpenAI Codex.
MIT license covers the submitted code and original illustration; biographical text remains Sayak's.
External project repositories remain their owners' work. No external imagery, logos or fonts are copied.
