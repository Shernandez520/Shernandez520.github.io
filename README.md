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
- `assets/app.js` — case-study filters, deep-link expansion and current-section navigation; content is accessible without JavaScript
- `Sheila_Hernandez_Resume.pdf` — explicitly approved public-facing résumé, available for download.
- `sheila.jpg` — existing portrait, with embedded metadata stripped

## Editorial safeguards

Project descriptions distinguish repository-documented functionality, firsthand workplace outcomes, and estimates. Batch volumes and runtimes vary, so the portfolio avoids fixed batch-size or processing-time claims and aggregate savings estimates. FINALIZER alone carries an estimated annual time-saving potential of approximately 500 labor hours, not measured savings. ArtCheck is an independent project; workplace automation is described separately. Quest interface work was coordination, not technical integration engineering. The résumé summary and approved public PDF omit private contacts and unverified achievements. Conceptual project illustrations are not application screenshots. Recruiter contact uses LinkedIn and an explicitly approved dedicated recruiting email address in both the hero and Connect section. On mobile, all seven navigation destinations are visible without sideways scrolling. Personal email remains private.

## Direct project links

Use `#artcheck`, `#finalizer`, `#image-sorting`, `#color-swap`, `#four51`, `#quest-fresenius`, or `#playbook` for focused recruiter outreach. Project links automatically reveal and expand the corresponding case study when JavaScript is available; without JavaScript, each anchor and native details control still works.

## Review and release

Review this iteration on a development branch before merging; no deployment workflow is included. Confirm résumé wording, public use of company details, links, portrait, and project descriptions before publishing.

## Checks

From this folder, run `python tests/static_check.py` (requires lxml) and `node tests/interaction_check.cjs` to check local links, IDs, assets, filter state and navigation logic. For real browser testing, install Playwright and Chromium (`pip install playwright`, then `playwright install chromium`), and run `python tests/smoke.py`. Set `CHROMIUM_PATH` if using an existing Chromium installation.
