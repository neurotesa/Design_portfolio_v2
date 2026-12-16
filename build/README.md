# Build sources

Pipeline that produces the site in the repo root. Not deployed (see `.vercelignore`).

- `build.py` — entry point: case pages from the Claude Design canvas (`expand.py` + `vals.js`), About, home wall (`field.py`), Skyro (`skyro_build.py` from `skyro-case.html`), then `finalize.py` (favicon, CV, contacts, language switch, Russian copy in `/ru/`).
- `shell.py` — shared top nav (Cases, Prototypes).
- `ru/ru_dict.py` — Russian translations of all page text.
- `skyro-case.html` — original Skyro case from the old portfolio.
- `gen_covers.py`, `covers.py`, `shotc.py` — case covers.

The Atria chart builder (`atria-try.html`) is built in https://github.com/siavolkova/Atria.
