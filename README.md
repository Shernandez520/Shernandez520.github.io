# SheilaOS · Aurora Edition

A lightweight, recruiter-first portfolio for Sheila Hernandez, focused on business systems, process improvement, implementation and AI-assisted workflow automation.

## Preview locally

No build system, packages or backend are required. From this folder:

```sh
python -m http.server 8000
```

Open http://localhost:8000. The site also works by opening index.html from a downloaded branch ZIP.

## Structure

- `index.html` — semantic sections, career history, project case studies, links
- `assets/styles.css` — responsive Aurora design system, focus styles and reduced motion
- `assets/app.js` — case-study filters and current-section navigation; content is accessible without JavaScript
- Résumé section links to LinkedIn pending approval of a replacement public PDF. The outdated PDF and Word copies are removed from this development branch only.
- `sheila.jpg` — existing portrait, with embedded metadata stripped

## Editorial safeguards

Project descriptions distinguish repository-documented functionality from outcomes. Nearly 800 hours is an estimated annual opportunity, not demonstrated savings. Quest interface work was coordination, not technical integration engineering. The résumé summary and planned public PDF omit private contacts and unverified achievements. Conceptual project illustrations are not application screenshots.

## Review and release

Review this iteration on a development branch before merging; no deployment workflow is included. Confirm résumé wording, public use of company details, links, portrait, and project descriptions before publishing.

## Checks

From this folder, run `python tests/static_check.py` (requires lxml) and `node tests/interaction_check.cjs` to check local links, IDs, assets, filter state and navigation logic. For real browser testing, install Playwright and Chromium (`pip install playwright`, then `playwright install chromium`), and run `python tests/smoke.py`. Set `CHROMIUM_PATH` if using an existing Chromium installation.
