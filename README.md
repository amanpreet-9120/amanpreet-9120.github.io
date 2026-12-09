# amanpreet-9120.github.io

Personal profile site for Amanpreet Kaur, AI engineer. A single static page (`index.html`) with images in `images/` and the CV in `Amanpreet-Kaur-CV.pdf`. Published with GitHub Pages from the `main` branch.

## Upwork page

`upwork/index.html` is a copy for Upwork proposals: no outside links, no contact details, no CV download, and hidden from search engines. Keep it in step with `index.html` when the content changes.

## Project pages

`work/` (main site) and `upwork/work/` (Upwork version, no outside links) hold one detailed page per project. They are generated from the built case studies with `python tools/build_work_pages.py <path to langkraft-website/out>`; re-run it after a case study changes.

`tools/custom_pages.py` builds the pages for projects that have no company case study (back-office agents, claims extraction, retail forecasting).
