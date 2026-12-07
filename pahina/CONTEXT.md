# pages — subpages contract

## Inputs
- Styles: `../assets/damit/yellow-dotted-wallpaper.css` first, then the page's own
  `../assets/damit/<page>.css` (privacy loads only `privacy.css`).
- Images/video: `../assets/litrato/`, `../assets/pelikula/` (relative to this folder).

## Process
One HTML file per page, semantic landmarks where the markup allows,
unique ids, meaningful `alt` text, internal links same-tab.

## Outputs
Rendered pages served from the repo root (`index.html` links here).

## Check
`python3 _tools/wala_nang_broken_link.py` passes (references resolve, no duplicate ids),
then click through from `index.html`.
