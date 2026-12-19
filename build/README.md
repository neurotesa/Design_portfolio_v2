# Build sources

Pipeline that produces the site in the repo root. Not deployed (see `.vercelignore`).

- `build.py` — entry point: case pages from the Claude Design canvas (`expand.py` + `vals.js`), About, home wall (`field.py`), Skyro (`skyro_build.py` from `skyro-case.html`), then `finalize.py` (favicon, CV, contacts, language switch, Russian copy in `/ru/`).
- `shell.py` — shared top nav (Cases, Prototypes).
- `ru/ru_dict.py` — Russian translations of all page text.
- `skyro-case.html` — original Skyro case from the old portfolio.
- `gen_covers.py`, `covers.py`, `shotc.py` — case covers.

The Atria chart builder (`atria-try.html`) is built in https://github.com/siavolkova/Atria.

## Starting in a new chat (fresh workspace)

1. Clone `siavolkova/Design_portfolio_v2`, `git checkout dark-preview`, then `sh build/tools/restore.sh` from the repo root. It puts the scripts where they expect to be (`/home/claude/deploy`, `/home/claude/ru`, `/home/claude/canvas/project`, `/home/claude/figparse`).
2. Canvas: Claude Design artifact `a820a920-a90a-4c76-abc3-681ef7f284e0` (https://claude.ai/artifact/Mm9Nn8FZY7mxWnfW71BdQB). `build/canvas/` is a snapshot; read the live files with the artifact tools before editing, the user edits there too.
3. `build/tools/blobmap.json` maps canvas `/_blob/<id>` to local files (`map`) and content types (`A`). Blobs whose file is missing must be fetched again with the artifact tools (read_asset) before building.
4. Build: `cd /home/claude/deploy && python3 build.py` (writes the site into the repo root, EN and `/ru/`).
5. Covers: `python3 /home/claude/shotcover_any.py Bitlime Sber ...` screenshots `[data-cover]` blocks of `Covers.dc.html` to `/home/claude/covers/<name>_new.png`; save as `assets/covers/<name>.webp` (1200x900, quality 90).
6. Figma: `.fig` files are parsed offline (`figparse/parse.mjs` to `nodes.json`, `render.mjs <nodeId> out.png <scale>` draws a node).
7. Push: commit on `dark-preview`, push it, then `git push origin dark-preview:main` (Vercel deploys main to volkova.website).

Rules from the owner: no arrow glyphs in links or buttons (chevrons or nothing); never delete existing work in Figma or the canvas; every case page has EN and RU.
