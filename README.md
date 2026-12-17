# Archivio social AyoSiteLab

Ramo `social` del repository del sito: qui stanno solo le grafiche dei post e il loro generatore. Il sito vive nel ramo `main` (GitHub Pages) e non viene toccato.

- `tools/render.py`: genera ogni slide in 4:5 (1080x1350, Instagram e Facebook) e 9:16 (1080x1920, TikTok). Rubriche e tipi di slide nella docstring.
- `specs/`: una spec JSON per post, chiamata per tema. `specs/modelli/`: le copertine delle sette rubriche.
- `AAAA-MM/`: le immagini pubblicate, per mese.

Uso: `python3 tools/render.py specs/<post>.json 2026-12` (servono Playwright con Chromium e Pillow).
URL pubblico: `https://raw.githubusercontent.com/viviamolarte-ai/ayositelab/social/<AAAA-MM>/<file>.jpg`

- `piano-testi.json`: calendario e testi completi di tutti i post (17/12/2026). Nel piano editoriale c’è la stessa copia.
- Prezzi: non si scrivono nei post; `compiti/redazione-9-17.md` è superato su prezzi e link inglese (il sito inglese è la pagina principale).
