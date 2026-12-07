# I-Singit Mo — entry catalog

Static ride-hailing concept site (plain HTML/CSS/JS, no build step).
This file routes; it carries no content. Detail lives in the
`CONTEXT.md` of each folder.

## Map

| Path | Job |
|---|---|
| `index.html` | Homepage (hero video, service circles, page links) |
| `pahina/` | Subpages: about, contact, drivers, privacy, ride form |
| `assets/damit/` | `base.css` shared ground recipe + one stylesheet per page |
| `assets/js/` | `home.js` homepage behaviour (scroll button, reduced-motion video pause) |
| `assets/litrato/` | Photos referenced by pages (keep lowercase ascii names) |
| `assets/pelikula/` | The hero background video |
| `_tools/` | Checks (link/id checker) |

## Where to go

| Task | Read first |
|---|---|
| Edit a page's look | its `assets/damit/<page>.css` (+ shared recipe in `base.css`) |
| Add a subpage | copy a file in `pahina/`, link it from `index.html` `.third_box` |
| Add an image | `assets/litrato/`, reference as `../assets/litrato/<name>` from `pahina/` |
| Change shared ground/type | `assets/damit/yellow-dotted-wallpaper.css` only — never copy the recipe per page |

## Invariants

- One home per fact: shared body recipe in `base.css`; per-page rules in that page's CSS.
- Internal links stay same-tab; no `<button>` inside `<a>`.
- Every image carries meaningful `alt`; ids are unique per document.

- House rule: names may be funny (pahina, damit, litrato) — paths must still make sense.

## Checks

- Run `python3 _tools/wala_nang_broken_link.py` — must print `pass`.
- Serve locally with `python3 -m http.server` and click through every page.
