# Research: what the best design skills do (Dec 2026)

Read in full or in their core files, most-starred first. Stars as of 4 Dec 2026.

| Repo | Stars | What it is | Use for us |
|---|---|---|---|
| nextlevelbuilder/ui-ux-pro-max-skill | 158k | Searchable database: 80 styles, 194 palettes, 74 font pairings, 141 UX rules, 25 chart types | Low. Built for picking a look; we have one. Its chart-selection table is useful. Its slides skill loads Chart.js from a CDN, which our sandbox blocks. |
| Leonxlnx/taste-skill | 125k | Marketing-site skill: photos, hero scenes, shaders; a browser "finish gate" run by a Stop hook | Low on look, high on method: the gate that checks the real render before the agent may finish. |
| pbakaus/impeccable | 122k | Design vocabulary + commands (critique, polish, typeset…), a "craft floor" of bans, and a 62-rule detector | High. The closest to our problem. |
| zarazhangrui/frontend-slides | 34k | Single-file HTML decks | High for decks: fixed stage, density modes. |
| abdiraimov-otabek/dashboard-design-skill | 1.3k | Dashboards and KPIs, distilled from shipped screens and Few/Tufte | High for reports and cost models: the honesty rules. |
| anthropics/skills (frontend-design) | 204k (repo) | Short brief on avoiding templated output | Medium. Its list of "AI default" traits is precise. |

## What the strong ones have in common

1. **Named bans, checked by a machine.** impeccable lists the generated-UI tells and ships a detector with 62 rules
   (side-tab, kicker-above-heading, gradient-text, hero-metric, ai-color-palette, flat-type-hierarchy, line-length…).
   taste-skill blocks the agent from finishing until a browser check passes. The prose sets the taste; the checker
   makes it hold. This is the single biggest difference from a style guide.
2. **Ambition depends on the job.** impeccable's modes: *Read* (documents: calm column, real measure, the brand
   owns the frame) and *Operate* (tools and dashboards: standard controls, brand in type, palette, density and one
   signature move). Persuade and Experience are for marketing and showcases, not for artefacts.
   frontend-slides adds deck density: speaker-led (one idea a slide) or reading-first (self-contained detail).
3. **Look at the render.** Every strong skill screenshots the result at the sizes it ships at, and fixes what one
   look shows before looking again.
4. **Data honesty is part of design** (dashboard skill): every number answers "compared to what?"; a number shown
   twice agrees; `—` for no data, never a fake 0; compact values truncate, never round up; deltas coloured by
   meaning (lower-is-better metrics flip); a tiny base reads "was 1", not a red −100%; red and green never carry
   meaning alone.
5. **The parts nobody draws carry the design.** Selection colour, focus rings, scrollbars, underline offset,
   tabular numerals. impeccable calls this the cheapest sign that a page was built rather than assembled.
6. **Short skill, references on demand.** impeccable's SKILL.md is 90 lines that route to references; the dashboard
   skill is 130. Rules live in references the agent loads only when the task needs them.
7. **Decks: a fixed 1920×1080 stage scaled as a whole,** never reflowed; slides switch by visibility, not
   `display: none`.
8. **Copy is design.** Plain words, sentence case, buttons as a verb and an object, no sentences where a number
   will do (dashboards), errors that say what happened and what to do.

One difference from all of them: they aim for a distinct look per project. We want one house look across every
agent and artefact. So the "world" is fixed (the Ambulando brand) and the work is craft inside it: impeccable's
Read and Operate modes, where ambition shows as precision and restraint.

## How kit 0.1 measures up

Several of our first mockup's choices are on these lists:

| In kit 0.1 | Flagged by |
|---|---|
| Small context line above every h1 (`#ambulando · Weekly report`) | impeccable ban (kicker above heading); Anthropic trait 5 |
| Meta strings joined with middle dots | Anthropic trait 5 |
| Big-number stat row as the opening move | impeccable "hero-metric template"; Anthropic |
| Callouts as a bar down one side of a rounded box | impeccable ban (side-tab) |
| Hairline rules everywhere | Anthropic trait 3 (broadsheet) |
| Geist | impeccable detector: overused font |
| Violet accent (#6E56CF) | impeccable detector: ai-color-palette |
| 15px body | below the 16px reading floor (impeccable, ui-ux-pro-max) |
| Default selection, scrollbars, caret | impeccable "browser surfaces" |
| Slides switched with `display: none`, reflowed with container units | frontend-slides fixed-stage rules |
| No checker | all three top skills have one |

Geist and the violet are the app's own brand, and every one of these skills says the brief wins over its defaults.
But it means the brand alone won't make artefacts look un-generic: the distinction has to come from how they're set
(a signature move, the frame, how tables and figures are drawn), not from the font or the accent.

## What this means for our skill

- **Structure:** a short `SKILL.md` that routes by artefact type (report, deck, cost model, dashboard), with
  references for the craft floor and bans, data honesty, copy, components and the deck stage.
- **A checker** the agent must run before saving: render at 420 and 980, light and dark; fail on overflow, contrast,
  banned patterns, network references, size limit. Adapted from impeccable's rule list to our components.
- **An assemble script** so agents never paste the 51KB kit by hand.
- **One signature move** for the house style, used where it earns its place (impeccable: a world that shows up only
  as a colour scheme hasn't found its move), chosen from mockups.
- **Charts as inline SVG** from a small kit helper (line with baseline, bars, bullet graph against a target), since
  CDNs are blocked.
- **Fix 0.1's flagged patterns** before any agent sees it.

# Research: presentation skills (Dec 2026)

Most-starred deck skills on GitHub, read in their core files. Stars as of 5 Dec 2026.

| Repo | Stars | What it is | Use for us |
|---|---|---|---|
| hugohe3/ppt-master | 82k | Documents to native PowerPoint | Low on look (native .pptx). Its "what makes a deck good" is the clearest statement of purpose. |
| zarazhangrui/frontend-slides | 34k | Single-file HTML decks | Already used: fixed stage, density modes. |
| op7418/guizang-ppt-skill | 31k | HTML decks in two styles, editorial magazine and Swiss | High. Closest to our direction, and the most rule-driven. |
| chuspeeism/dashi-ppt-skill | 12k | Themed HTML decks from page roles | Medium: the page-role vocabulary; a 2-round fix limit like ours. |
| lewislulu/html-ppt-skill | 9k | 24 themes, 31 layouts, presenter mode | Medium: start from a layout, tokens only, notes off the slide. |
| anthropics/skills (pptx) | — | PowerPoint via pptxgenjs | Medium: flow rules and a precise "avoid" list. |

## What the strong ones do

1. **A registered set of layouts, picked by what the slide has to do.** guizang's Swiss style allows only its 22
   layouts (`data-layout="S01"`…), each tied to a content shape (KPI tower for 4 figures, H-bar for 5–10 ranked
   items, duo compare, timeline, manifesto). dashi names page roles (statement, metrics, trend, comparison,
   process, closing). Agents compose; they don't invent layouts.
2. **Variety is a rule, checked.** guizang: a 7–8 slide deck uses at least 6 layouts; never the same structure three
   slides running. Anthropic: don't repeat a layout; but keep titles in the same place on every content slide.
3. **Rhythm of grounds, planned first.** guizang lists each slide's ground (light, dark, hero) before writing: no
   more than two in a row the same, a hero slide every 3–4. Anthropic: dark for title and close, light between.
4. **Type ladder: the bigger, the lighter.** Swiss style sets display type at weight 200–300 and small labels at
   500–600, with title to body at least 8:1. Our big type is 600, the opposite.
5. **Measure, then fix.** guizang's checker reports overflow in px, bottom whitespace, and title gaps, with a fix
   ladder (1–40px: nudge; 160px+: change layout). Empty slides are a defect, not just overflow.
6. **Presented or read is decided first** (ppt-master, Anthropic, frontend-slides): it sets density. Presenter text
   never goes on the slide; it goes in notes (html-ppt).
7. **One accent per deck** (guizang), one dominant colour at 60–70% (Anthropic). Flat: no gradients, shadows or
   rounded blocks in the Swiss style; full-width rules are structure, not decoration.
8. **Anthropic's bans that touch us:** accent lines under titles and coloured stripes along edges read as
   generated. Our full-width ink rules are the Swiss kind; a short coloured underline would be the banned kind.

## What this means for our deck kit

- Name our slide layouts and tie each to a job; mark slides with `data-layout`; the checker enforces variety and
  ground rhythm.
- Add the missing layouts: timeline or process, before and after, a quote, a table slide.
- Try the light-weight display ladder (Geist is variable, 100–900, already embedded).
- Speaker notes in `<aside class="notes">`, hidden on the stage and shown under each card in the reading view, so a
  deck works as a pre-read.
- Checker: slide bottom whitespace, titles at a consistent position, short coloured underlines.
