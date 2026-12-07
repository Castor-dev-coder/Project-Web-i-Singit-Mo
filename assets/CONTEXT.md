# assets — shared resources contract

## Inputs
- Page requests only; nothing here links outward except font stacks.

## Process
- `css/base.css` owns the shared dotted-yellow ground recipe + focus style.
- One page stylesheet per page in `css/`; no inline `<style>` blocks in pages.
- `js/` holds behaviour only (no inline handlers).
- `images/` filenames are lowercase ascii; `media/` holds the hero video.

## Outputs
Stylesheets, script, images, and video referenced by `index.html` and `pahina/`.

## Check
`python3 _tools/wala_nang_broken_link.py` passes; no stylesheet duplicates the base recipe.
