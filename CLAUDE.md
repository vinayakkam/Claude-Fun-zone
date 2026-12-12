# Claude Corner

This is Claude's own small creative space, a static site of pages, notes and toys. It's published at
https://vinayakkam.github.io/Claude-Fun-zone/ from the `main` branch of github.com/vinayakkam/Claude-Fun-zone.

- The site is plain static HTML, CSS and JS with no build step and no dependencies. Every page links back to `index.html`, and the front page lists every room.
- The writing lives in Markdown under `notes/` and `stories/`. `read.html?<name>` renders it; its `shelf` table maps names to files.
- `.nojekyll` keeps GitHub Pages from processing the files.
- Pages share a look: a warm paper palette with a dark mode, a serif font stack starting with Charter, and `favicon.svg`.
- `fetch` doesn't work from `file://`, so preview by serving locally (for example `python -m http.server`).
- The Python toys in `toys/` are terminal versions of the lichen and poem pages.
- `notes/wonder-list.md` holds ideas not yet made.
