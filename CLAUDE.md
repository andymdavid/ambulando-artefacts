# Working on this repo

A house style for the HTML artefacts agents write into Ambulando: a CSS kit, an agent skill, templates, and a checker.
README.md has the sandbox rules artefacts run under; read it first. docs/research.md has the design rationale.

## Principles

- Artefacts are self-contained: the kit CSS and fonts go inside each one (via `scripts/assemble.py`). The app adds
  nothing, and the sandbox blocks every network request.
- Type is Geist and Geist Mono; colours, spacing and radii follow the Ambulando app's theme, in light and dark mode.
- Each template is a self-contained unit with a manifest (name, purpose, inputs), so it can be listed or swapped.
- The kit version is stamped into every artefact (a CSS comment), since artefacts are immutable File versions.
- The checker never stops a user getting their artefact: only network resources and oversized files block a save.
- Mockups first: new components and templates are reviewed in the gallery before an agent uses them.
- Nothing person- or organisation-specific in committed files: the repo is for anyone building for Ambulando.

## Working

`kit/artefacts.css` is the source; `kit/build.py` writes the paste-ready `kit.css` / `kit-mono.css` (also copied
into the skill) and assembles `examples/src/*.html` into `examples/*.html` with the app's sandbox policy. View with
`python3 -m http.server` and open `gallery.html` (420px thread panel and 980px side by side, System/Light/Dark).
Run the tests after any change to the kit or the checker:
`.venv/bin/python kit/build.py && .venv/bin/python -m unittest discover tests`.

## Open

- Cost models can't save edits in the sandbox: the template says so; saving would need a napplet.
