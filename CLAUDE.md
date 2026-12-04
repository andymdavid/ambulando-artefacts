# Working on this repo

Andy's repo for the Ambulando artefact style (Pete's idea: a repo of skills and templated artefacts, given to his
agents and possibly the default for cloud agents; later perhaps an artefact/napplet marketplace). README.md has the
sandbox rules; read it first.

## Agreed so far

- Artefacts are self-contained: the kit CSS and fonts are pasted into each one. The app adds nothing.
- Type: Geist and Geist Mono, matching the Ambulando UX lab app (`Ambulando/Theme/AmbTypography.swift` in
  `~/Coding/Ambulando-UX-Lab`, `lab` branch). Colours, spacing and radii come from that app's
  `Ambulando/Theme/AmbulandoTheme.swift`, with light and dark mode.
- Each template is a self-contained unit with a manifest (name, purpose, inputs), so it can later be listed or swapped.
- Stamp the kit version into every artefact (a comment), since artefacts are immutable File versions.
- Mockups first: first templates are report, presentation and cost model, reviewed as a gallery before anything goes
  to an agent.

## Repo

GitHub: `andymdavid/ambulando-artefacts` (private). Push only when Andy asks.

`kit/artefacts.css` is the source; `kit/build.py` writes the paste-ready `kit.css` / `kit-mono.css` and assembles
`examples/src/*.html` into `examples/*.html` with the app's CSP. View with `python3 -m http.server` and open
`gallery.html` (420pt thread panel and 980pt side by side, System/Light/Dark).

## Open

- How Pete's agents load skills (Autopilot side). Pete wires the skill in; this repo only provides it.
- Cost models can't save edits in the sandbox: say so in the template, or it needs a napplet later.
