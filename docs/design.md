# Software design

## Sitemap

One complete document per locale: `index.html` (English default), `en.html`, `kk.html`, `ru.html`, `ka.html`.
Each contains Home > About > Education > Projects > Beyond code > Future > Contact/Privacy.
The header links to About, Education, Projects, Beyond code and Contact; Home is the wordmark. Language links exist on all four pages. A shared multilingual `404.html` offers recovery to every locale.

## Architecture and storage

A Python generator escapes text from one JSON content dictionary and writes semantic HTML. All locales share CSS, JavaScript and local SVG assets. Static pages are uploaded to InfinityFree; there is no server application, database, authentication or form submission. Navigation is native anchors. The optional script controls project filtering and the mobile menu. No localStorage/cookies are used. With JavaScript present, a safe current section hash is copied into the language destination. Without it, language selection still opens a complete page.

Repository map: content/ (translations), scripts/ (generation, checks, documentation/PDF tools), site/ (deployable release), tests/ (Node VM harness), docs/ (requirements, ethics, diagrams, decisions), evidence/ (receipts, screenshots, AI exchanges). Upload only site/.

Editable UML source: `interaction.mmd` (sequence), `components.mmd` (component relationships). Editable wireframe and sitemap source: `wireframes.json` and `sitemap.mmd`.

## Design decisions and trade-offs

DD-01 Four generated static documents instead of a SPA. Advantages: complete crawled/indexed content, real translated metadata, dependable no-JS language links, easy free static hosting. Cost: duplicated generated HTML; one template and dictionary prevent manual drift.
DD-02 Shared JSON source rather than texts scattered through HTML. Advantages: nested schema parity, escaping, complete inventories. Cost: Python is needed for editing/regeneration, though hosting needs no Python.
DD-03 Original geometric art rather than portraits or scraped images. Advantages: distinctive visual identity, low payload, clear ownership and no third-party photo consent. Cost: less personal photographic presence.
DD-04 Progressive enhancement instead of JS-only navigation. Essential links start visible on mobile; JS applies an enhanced class only after handlers exist. Advantage: resilient navigation; cost: a brief visible-menu transition may occur during load.
DD-05 GitHub professional link rather than a backend form or login. Advantage: avoids unnecessary personal-data collection and authentication attack surface. Cost: no direct on-site messaging; forms and authentication tests are not applicable.
DD-06 No long-lived caching for this unversioned release. Advantage: fixes are not obscured by stale CSS/JS during evaluation. Cost: repeat visits cannot exploit aggressive asset caching. Revisit with fingerprinted filenames.

Accessibility: one H1, logical sections/headings, labelled nav, native links/buttons/details, image alternatives, visible focus, live filter status, language declarations and reduced-motion CSS. Targets WCAG AA; full conformance is not asserted from source checks.
