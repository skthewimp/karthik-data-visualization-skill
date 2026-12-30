# Changelog

## Unreleased

### New skill: dashboard-design

- For designing the page once a dashboard has been decided on. Different users need different
  metrics, so all of them stay, grouped so that each user finds theirs.
- A dashboard reports what is happening, with little behind clicks and the unusual made to
  stand out. Rows of numbers get conditional formatting by default.
- Says how to choose what leads the page, how to make it lead, when a section gets its own smaller lead,
  and how far apart the sizes should be. Colours and fonts defer
  to a brand or style guide when there is one.
- Says when to keep a map and when places belong in a table or chart. `dataviz-selector` has the same
  test in short, and `karthik-table-style` now asks for continuous shading, not bands.
- Public dashboards also offer the full data file, lookup of one's own case, and a link for every view.
- `dataviz-orchestrator` hands dashboard planning to it.

### New skill: machine-learning (was model-diagnosis)

- Covers building a model as well as improving one: what is being estimated, how the observations arose, how
  variables are constructed and combined, and why the model gives a particular answer.
- Reads individual cases to get ideas and to test them, in place of tuning and score-chasing. Changes are
  made one at a time, and what got worse is read as closely as what got better.
- Each change means refitting the whole model. Corrections stacked on a frozen model are ruled out, and a run
  of complaints is a reason to go back to the question. Also asks for a count of usable rows against rows used,
  a look at the most important cases in sample, and a check that answers are stable.
- Descriptive and predictive models are treated as different jobs. No fixed steps, sample sizes, output files or
  stopping rules.
- Eight test problems in `machine-learning/evals`, with scripts to run and score them.
- `dataviz-orchestrator`, `exploratory-notebook`, `karthik-analysis-planner` and
  `karthik-r-analysis-style` hand model questions to it.

### New skill: data-story

- "Make a data story out of this" now means the analysis a published piece needs: a peg, the
  right measure, a test of the reader's obvious explanation, the turn, named exceptions, the
  check most likely to kill the finding, and two to four beats with a chart each.

### No bars in side-by-side columns

- `karthik-data-visualization`, `dataviz-selector`, `dataviz-eval`, `karthik-r-analysis-style`: bars
  are never faceted into columns or given a second, offset column. All bars share one zero.

### New skill: exploratory-notebook

- "Explore this data" now means ask, run one probe, look at the output, and let it raise the next
  question, depth first. Replaces row-count and missing-value EDA.
- When a thread runs out, come back to the top: run what was left open, and ask what the untouched
  data could explain or overturn. Check a column against another before building on it.
- `karthik-r-analysis-style`: starter skeleton no longer opens with row counts and coverage.

### Notebooks fix figure size per chunk

- `karthik-r-analysis-style`: chart chunks set `fig.width`/`fig.height` in the chunk header, and title,
  subtitle and label wrapping is tuned to that size. Still no global `opts_chunk$set` or captions.

### One item among many: crowding versus too many panels

- `karthik-data-visualization`, `dataviz-selector`, `dataviz-eval`: a shared panel with the
  focal line coloured works while the lines stay readable (roughly up to five); beyond that,
  small multiples with the focal item first. Framed as a trade-off, not a hard count.

### dataviz-selector lined up with the eval preference quiz

- One-among-many stories prefer small multiples with the focal item first; focal-plus-muted
  only when items share a panel. Equal-status items get one colour, not necessarily grey.
- Shares changing over time default to one labelled line per part; 100% stacks only for broad
  mix at one or a few points.

### karthik-data-visualization lined up with the eval preference quiz

- Crowded end labels: nudge apart with leader lines before falling back to a legend.
- Neutral marks can be one quiet colour, not necessarily grey; one-among-many stories prefer
  small multiples with the focal item first over focal-plus-grey.
- New rules: points on time-series lines, log axis across orders of magnitude, separate panels
  instead of dual y-axes, lines for shares over time, free scales when panel sizes differ and
  shape is the message, no "Year"-style axis titles, dotted line + short label for events, two
  or three explanatory callouts welcome, definitions and source in a small footnote.

### dataviz-eval rebuilt from Karthik's answers

- Cut from ~3,200 words to ~1,100. Removed blind expert/audience reads, the six-gate table,
  failure codes, the creator-system benchmark and `references/evaluation-framework.md`.
- Four checks in order: analysis right, point lands fast, readable at display size, no junk.
- Lenient: must-fix only when the chart misleads or blocks a quick read; the rest is polish.
  Small-but-readable text and a slightly better available form are polish, not Revise/Redesign.
- Output is a one-line verdict plus every problem ranked, one line each.
- New "Karthik's preferences" section from a this-or-that quiz (labels over legends, labels
  over value axes, points on lines, fitted axes, claim titles, footnoted definitions and source,
  explanatory callouts, small multiples, no dual axes, log axes, pies for 2-3 parts, tables).
- The earlier notebook-mining calibration (591627e) was reverted in 2df9f65.

### Pies for a long tail, and whitespace as waste

- From the blog post "Eating humble pie": `dataviz-selector` now allows a directly labelled
  pie, donut or treemap for two or three parts or for many parts with a long tail of minor
  ones, since an area form keeps a fixed footprint while bars spend a row on every minor part.
- `karthik-data-visualization`: high data-ink has a floor. A mostly blank canvas or text cut
  too small to read is waste too; change the form or shrink the canvas.
- `docs/skills/karthik-powerpoint-style.md`: pies no longer in the deck clutter list; same
  two cases apply.

### What not to do

- New `docs/what-not-to-do.md`: how per-chart fixes, tool accretion and process docs made the
  skills and the repair site worse between 20 Aug and 30 Sep, the eleven working assumptions
  behind it, warning signs, and a check before adding a rule, tool or stage. `AGENTS.md`
  carries a short version.

### General rules recovered from the rolled-back work

- Reviewed everything the rollback deleted and restored the rules that hold for any chart:
  - `karthik-data-visualization`: claim-first title that keeps subject and scope; sans
    typeface; label only reading-carrying marks; one thing pops first, emphasis beyond
    colour; axis fits the data, not the unit's range; residual bucket never focal; verify
    labels against the transformed data; observed-to-projected changes style, not identity.
  - `dataviz-selector`: ordered axes keep their sequence; a signed change is never a share;
    summing to 100% is not a reason to stack; log axes only for position encodings; prompt
    form requests override defaults; no redundant panels; switch to a position form instead
    of truncating bars.
  - `dataviz-fix`: the primary encoded dimension is a key message; message is not form; keep a
    defensible source form, no lateral swaps; hard to recover is not grounds to drop; don't
    reproduce interface chrome.
  - `dataviz-critique`: rank contrast and colour findings by the reading they break.

### Chart skills rolled back to the 15 Aug baseline

- `karthik-data-visualization`, `dataviz-selector`, `dataviz-critique` and `chart-annotations`
  are back to their text at `3694a0e` (15 Aug). Between then and now they collected rules
  written to fix individual charts (axis ranges, bar label placement, label wrapping,
  heatmap outliers, ranking orientation) and grew two to four times longer.
- `dataviz-selector` keeps five general guardrails from the later work: channel accuracy
  order, no dual axes to imply co-movement, shared scales for compared panels, tables as a
  legitimate verdict, no invented groupings. `karthik-data-visualization` points at
  `dataviz-color` and `dataviz-precision`.
- The data-visualization style guide reference is restored.
- Removed the construct pipeline: `dataviz-construct`, `dataviz-idea-critique`,
  `dataviz-execution`, `dataviz-extract`, `karthik-evidence-builder`, and the
  `ggplot2-repair-patterns` reference.
- `dataviz-orchestrator` is back as the dataset-to-story entry point. `dataviz-fix` is back as
  the repair entry point, rewritten without the case manager, Hermes coupling and blind
  reviewer machinery, keeping the repair loop and the do-not-overfit learning rule.
- Kept as they were: `dataviz-color`, `dataviz-precision`, `karthik-table-style`,
  `karthik-r-code-style`, `karthik-r-analysis-style`, `chart-explainer`, `dataviz-eval` and
  the two MCP tools.

### Construct runs in one context with fixed budgets

- `dataviz-construct` no longer tells the model to dispatch each stage as its own subagent.
  Every stage is a step in one context; subagents only when the user asks.
- A stage's skill is opened only when its decision is in doubt.
- Fixed budgets: the idea check gets at most one revise; execution is one render, one look,
  at most one correction and re-render, then deliver. Execution fixes go straight into the
  chart code instead of a numbered handoff back to build.
- Follow-up charts (variant, split, filter, recolour, retitle, resize) edit the existing chart
  code and skip insight, select and the idea check.

### MCP server down to two tools

- Removed `read_marks_from_anchors` and `recommend_scale_transform` (and `mark_read.py`,
  `scale_transform.py`). `dataviz-extract` now writes out the bracket interpolation itself
  (linear or log-space, in code for many cells); `dataviz-selector` judges log vs linear from
  the actual dynamic range and skew. The server keeps `recommend_colours` and
  `recommend_precision`.

### Earlier: MCP server down to four tools

- The MCP server now exposes only `recommend_colours`, `recommend_precision`,
  `recommend_scale_transform` and `read_marks_from_anchors`.
- Removed the render and inspect tools (`render_and_inspect_chart`, `inspect_rendered_chart`,
  `refit_chart`, `probe_renderers`) with their modules (`rendering.py`, `inspection.py`,
  `refit.py`, `layout.py`, `review_views.py`, `artifacts.py`) and fixtures. Charts are now
  rendered with the project's own renderer and checked by eye at delivery size;
  `dataviz-execution` keeps the same canvas / placement / semantic routing and ink checks as
  things to look for, not inspector flags.
- Removed `validate_palette`, `validate_scale`, `recommend_continuous_scale` and
  `extract_palette_from_image` as tools. `recommend_colours` still scores its own assignment
  internally and returns it as `validation`; continuous scales and source hues are chosen by
  hand under the rules in `dataviz-color`.
- Dropped the `matplotlib` and `numpy` dependencies and the `integration` test marker. The
  suite now runs in about a second.

### Earlier: MCP server down to twelve tools

- Removed `render_chart` and `compare_chart_artifacts` from the MCP server. No skill called
  either: `render_and_inspect_chart` already renders and inspects in one call, and the
  execution gate re-inspects a revision directly. `dataviz_mcp/comparison.py` is deleted;
  the Matplotlib `render_chart` function stays inside `rendering.py` as the renderer behind
  `render_and_inspect_chart`.

### Loose ends from the cleanup

- **`dataviz-construct` defines its own select flags.** `builder`, the four `needs_*` flags,
  `exact_lookup_required` and the `colour_plan` were only defined in the deleted contract
  module; the select step now says what each means.
- **Inspector no longer routes to removed tools.** `correction_plan.placement.route` and the
  refit docs pointed at `place_on_marks` / `recommend_text_placement` / `recommend_labels`;
  placement now goes back to the chart code.
- **Dead code gone:** `color_math.better_ink` / `text_ink`, the unused `require_r_table`
  fixture, and the `r/*.R` package-data entry for a directory that no longer exists.
- **Local clutter gone.** The selector's private dev notes and judge script (unused by any
  skill) and their placeholder READMEs are deleted; `.gitignore` keeps only OS/cache
  patterns and the R analysis skill's private notes.
- **Stale references removed.** The unlinked `karthik-data-visualization/references/` style
  guide, and the R analysis skill's superseded audit notes (only `style-observations.md`, which
  the skill reads, stays private).
- **Last dangling pointers.** `chart-explainer` docs no longer name the removed
  `chart-improver`; `sync.sh` lists `posit` in its `--surface` error.
- **No pointers to skills outside this repo.** `chart-explainer` no longer hands off to
  `karthik-writing-style`, which third-party installs don't have.
- **One Python environment, one install command.** `uv.lock` (a uv-project lockfile nothing
  used, which `uv sync` would turn into a project `.venv`) is gone; both READMEs install with
  `python3 -m pip install -e .` into the existing environment.
- `recommend_continuous_scale` and `validate_scale` are now documented in
  `dataviz_mcp/README.md` and the MCP implementation map.

### Twenty-four skills down to twenty

Four skills were either always loaded with another or restated it, so they are merged in.

- **`dataviz-aesthetic` -> `dataviz-execution`.** The composition lens already ran in the same
  review as the defect checks. Its five questions now sit in the execution gate itself.
- **`dataviz-brief` -> `dataviz-critique`.** The brief's key-messages reasoning was a copy of
  critique's. Critique gains a repair-brief role that adds audience, constraints, the
  `bounded-edit` / `redesign` mode and keep-notes, and still opens without a fault-list.
- **`dataviz-orchestrator` and `dataviz-fix` -> `dataviz-construct`.** Both were thin front
  halves handing into construct. Construct now runs from either end: create
  (discover -> contract -> clean) or repair (diagnose + extract), then the shared tail.
- References, READMEs and `docs/skills/` updated; the four doc pages are gone.

### Development machinery removed

The repo is now skills plus the optional MCP server, nothing else.

- **Removed:** the local repair tester (`tester/`), the audited case manager
  (`dataviz-fix/*/scripts/case_manager.py` and its tests), the staged-pipeline contract module
  (`dataviz_mcp/stage_contracts.py`), its routing parser (`handoff.py`) and the case-record
  benchmark (`benchmark.py`). About 9,000 lines.
- **Skills keep the pipeline.** The staged process lives in the skills themselves
  (`dataviz-construct`, `dataviz-fix`, `dataviz-orchestrator`); the pointers to schema
  constants in the deleted module are gone.
- `dataviz-eval`'s creator-system benchmark is a skill protocol, not code, and stays.
- The `test` extra is just `pytest` now. Full suite: 150 tests in 23s.

### A newcomer can find their way in

- **README starts with the person, not the agent.** A "you have / use / what happens" table
  points at the five real entry points, `karthik-data-visualization` is named as the whole
  thing for a single chart, the pipeline is one diagram, and the twenty-four skills are grouped
  by job instead of listed in the order they were built. The stale install-path list, the
  per-skill repeats of `docs/skills/`, and two stale lines (aesthetic "after execution clears
  the defects", table "drawn by the table tools") are gone.
- **Skills degrade without the MCP server.** `dataviz-color`, `dataviz-precision` and
  `karthik-data-visualization` say how to apply their rules by hand when the tools are absent.
- **No broken links in a fresh clone.** `karthik-r-analysis-style` pointed at private
  `references/` files that are gitignored; it now treats them as optional.
- `docs/plans/` removed (both plans were about the repair site or already built); `docs/README.md`
  indexes all twenty-four skill pages.

### Follow-up cleanup: no skill or contract still points at a removed tool

- **Stage contracts match the skills again.** The select, build and execution prompts in
  `stage_contracts.py` still told models to call `scaffold_chart`, `check_chart`,
  `place_on_marks`, `recommend_table_layout` and friends. They now state the same principles
  as `dataviz-construct`. The scaffold-only fields (`plot_data`, `panels`, `x_kind`,
  `value_labels`, `zero_baseline`, `value_encoding`, `plot_data_path`) are gone; routing is
  back to `builder` plus the four `needs_*` flags.
- **Dead inspector checks removed.** `FRAME_PLAN_MISMATCH`, `TEXT_PLAN_MISMATCH`,
  `TREATMENT_NOT_DRAWN` and `plan_checks` only compared the export against outputs of the
  removed tools. The renderers no longer emit the data-to-pixel `transforms` that only
  `place_on_marks` read. `precision.number_formats` (site-driver only) is gone too.
- **Skill contradictions fixed.** `dataviz-orchestrator` no longer claims build loads
  colour, precision and explainer skills, and names `dataviz-aesthetic` at the execution gate.
  `karthik-data-visualization` checks composition in the same look as defects, not after.
  `chart-annotations` reproduces insight's numbers inside the pipeline. Stale plan tokens
  (`panel_groups`, `higher_is_better`, `commensurable`) are plain words now.
- **Tests: 258 in 90s down to 244 in 30s.** The case-manager suite calls the CLI in-process
  instead of spawning an interpreter per command (60s to 4s). Tests for removed behaviour and
  their fixtures are deleted, a few parallel one-liners are merged, and the concatenated test
  files have one import block each.

### Simpler public repo: site-only machinery removed

Most of what went in after mid-August was built to keep the repair website's
scaffold pipeline safe on cheap models. Chart Doctor, the rewrite of that site,
does without it, and it made this repo hard for anyone else to pick up.

- **Twelve MCP tools removed:** `scaffold_chart`, `check_chart`, `prepare_plot_data`,
  `default_plot_data_map`, `reserve_frame`, `place_on_marks`, `place_bar_value_labels`,
  `recommend_text_placement`, `recommend_labels`, `recommend_layout`,
  `recommend_table_layout`, `render_table_from_plan`, with their modules and tests.
- **Fourteen stay:** render, inspect, refit and compare (the tools that lifted chart
  quality when they arrived in mid-August), plus colour, precision, scale-transform
  and mark-reading. Tables are still gated through `render_and_inspect_chart(content="table")`.
- **Skills no longer depend on the removed tools.** `dataviz-construct`,
  `karthik-data-visualization`, `dataviz-execution`, `karthik-table-style`,
  `dataviz-selector` and `chart-annotations` now state the principle (size from content,
  place labels from their marks, let the renderer's repel layer de-collide) instead of
  a tool call.
- Internal planning docs for the site pipeline removed. The tester and case manager stay.

### Plans compile before build

In the 2026-09-29 canonical run nearly every first-build defect that forced a revision was known
before the first render - a tool had warned, or had quietly defaulted - and nothing acted on it
until the reviewer. The scaffold is now the plan's compile step.

- **`scaffold_chart` returns `violations` and `resolutions`.** A plan the page cannot hold, where
  the fix is a design choice, is a violation with what was measured, the options and a fallback -
  first `END_LABELS_DONT_FIT` (series names that cannot stack in the panel height), which used to
  be a warning the build ignored. A setting with one right answer (an unknown routing word) is
  fixed and listed as a resolution. With `resolve`, the scaffold applies each fallback itself:
  one panel per series, the grid chosen toward a line's pleasant shape, the scale shared unless a
  series would flatten below half the pooled range. The driver routes violations to select once
  and scaffolds the second plan with `resolve`, so a run never fails on it.
- **An asked-for `group_align` yields when it outgrows the page.** When the requested arrangement
  only fits past the ceiling and another arrangement fits and lands nearer the target aspect,
  `recommend_layout` uses that one and says so (a two-panel total and detail went 1906px wide at
  a square target; text then shrank to 42% at delivery).
- **`SERIES_UNNAMED`.** `check_chart` flags a chart whose plan names series directly when no
  drawn text names them (grouped bars coloured by series with values only). The marks brief says
  to name each series once, where it first appears, not on every mark.
- **Dumbbell ends read outward.** `point_labels()` places the lower end's value before it and the
  higher's after it for a pair on one category, so the two never meet over a short connector;
  lines keep the inward rule. The brief asks for one label per point (a growth rate joins its
  value), not a second label layer placed blind to the first.
- **House defaults in the scaffold.** A discrete or date axis loses its title (the tick labels
  name the categories). A hidden value axis hands its unit - `%` or a currency sign from its
  title - to the value labels. A panel whose categories are series elsewhere on the page is told
  to colour them by that series. The subtitle guidance says a copied source header is not a fact.
- The select stage is told the routing words are a closed menu and how to answer a SCAFFOLD
  VIOLATIONS section.

### Review flags are evidence, not orders

A downstream review integration reported false positives from the inspector and overcorrection
from the review skills. Four were reproduced here.

- **Year ticks read as a value axis.** `REDUNDANT_VALUE_AXIS` took any numeric-looking tick as the
  value axis, so labelled points over a year axis with the value axis hidden asked for the years
  to be dropped. Tick labels now carry their pixel direction (`axis: x|y`, from matplotlib's
  axis and ggplot's `axis-b/l/t/r` strip), and the check fits each axis's own tick scale per
  panel and flags it only when the direct labels' printed values land where those labels sit.
  Matplotlib no longer records tick texts it never draws (hidden axes, ticks past the view
  limits), which had also leaked into the check. The flag is now `low`: an eraser suggestion for
  the reviewer to confirm, not a geometry failure.
- **Inside-bar labels flagged as collisions.** `TEXT_MARK_COLLISION` fired on any undeclared text
  over a mark. Text wholly inside one filled mark is now placement; its legibility is the
  against-fill contrast check, which now also covers annotations. Only text straddling a mark's
  edge collides.
- **Mechanical flags treated as mandatory.** `dataviz-execution` said `REDUNDANT_VALUE_AXIS` and
  series-faceted colour "require revision"; both now read as evidence to confirm on the export. `dataviz-fix`'s case manager refused `Send` while any high or medium flag
  stood, even a false one; the reviewer can now dismiss a flag in `dismissed_inspection_flags`
  with its code and the observed reason.
- **Overcorrection for contrast, colour and emphasis.** Execution, aesthetic, critique and eval
  now separate necessary correction (names the reading it breaks) from optional polish, which
  stays out of the correction. Eval's series-separation item asks whether the reader ever has to
  tell two near-hues apart by colour, not whether they exist.
- **Missed form, composition and precision problems.** The cause was structural, not missing
  wording: eval's element walk is what reviewers execute, and form fit, first read and numeric
  label precision sat in prose outside it. They are now walk items. Execution's "no deviations and
  no inspection defect: skip the correction" line let a clean tool pass skip the review; it now
  requires the model's own review to be clean too (skill and `_CONSTRUCT_EXECUTION`).
- **Substantive qualifications removed.** Eval and execution listed "estimated" and "not causation"
  as hedges to strip. The test is now who the text is about: notes on the chart's making go;
  qualifications about the data's world stay. Missing context (unit, population, source) stays
  unknown and is never a required change.

### Multi-panel charts stay on the scaffold

In the 28 September canonical run, three of seven cases skipped the scaffold (`no_usable_plot_map`),
and two of those were multi-panel. Case 03 put total usage above ten model lines over the same
53 weeks, and case 06 put category revenue bars next to a panel of totals taken from a different
column. The old panel groups could only split one role map by category, so neither design fit.
Case 04 was a single panel that fell off for another reason: its observed/projected status
column had no role, so the whitelist dropped it.

- **`prepare_plot_data(panels=[...])`.** Each panel gets its own role map (`role`, `x`, `value`,
  `series`, `labels`, `status`, ...), plus `where` to keep only some rows, and can read its own
  table. The panels stack into one frame, with a `region` column naming each row's panel, so
  panel membership is fixed when the frame is built instead of being matched up later by
  category. Category-name membership (`layout.regions[].categories`) is removed.
- **`status` role.** An observation's printed state (observed / projected) now rides on its row.
  `line_segments(d, "status")` uses it to change line style at the boundary.
- **Each panel is a full scaffold.** `scaffold_chart(panels=[...])` gives a panel its own
  `x_kind`, orientation, `value_labels`, zero baseline, value encoding, number format, axis
  titles and `heading`. A bar panel can sit beside a line panel, a date axis beside a discrete
  one, dollars beside percent. The model fills one `chart_marks_<panel>(d, fmt_value)` per panel,
  and `fmt_value` arrives in that panel's format. Panels that show one measure (one number
  format) share a value range unless a panel sets `value_scale: own` or one panel would spread
  over less than half the shared range (a total would flatten its parts); `value_scale: shared`
  insists. Matplotlib now draws panels too, one gridspec per box.
- **Panels arranged in a grid.** `recommend_layout(group_align=...)` stacks panel groups in one
  column (`x`, read against a shared x axis), sets them in one row (`y`, read along shared
  category rows), or picks whichever arrangement lands nearest the target aspect without leaving
  a row mostly empty beside a short group (`auto`).
- **`check_chart` per panel.** Observations are keyed by panel, so the same week in two panels
  is not confused. Geometry (value or interval) and value encoding are read per panel. A marks
  function that drops its `fmt_value` argument gets a named fix. Segments drawn between two
  observations count as reaching both ends, so a label at a projected endpoint is no longer
  reported as detached.
- **Harder helpers.** A panel without series adds no blank series to the palette, every panel
  draws from the page palette, a long discrete axis labels every k-th category so labels do not
  overlap, and `end_labels()` prints each name once at its line's last point even when it is
  handed every row.
- Select schema: `plot_data.panels`, `plot_data.status`, and a `panels` list of per-panel
  settings. The build brief and the construct, builder and selector skills now describe panels
  of different forms.

### Line-end names wrap; sparse date axes tick only where the data is

In the 25 September canonical run, case 04 (seven food groups, 1970-2050) spent half its 1200px
canvas on a right margin sized for "Vegetable oils, oilseeds and products (oil eq.) - 4%" on one
line, and its x axis ticked 1980 and 1990 - years the source names in its title but withholds
values for - so the labels ran together.

- **`end_labels()` wraps.** The scaffold caps the line-end band at the same fraction of the plot a
  horizontal bar's category band gets, and wraps longer names on whole words (`end_label_chars`),
  widening only as far as the stacked names need to fit the panel's height. The right margin is
  sized from the measured widest wrapped line. A letterless token (the " - 37%" joining a value to
  its name) never breaks from its neighbour, and stacked names are a font size apart so one block
  reads apart from the next.
- **Date axes tick at the data's own dates** when each date clears its neighbour by a label's
  width (ggplot `scale_x_date(breaks = ...)`, matplotlib `FixedLocator`); a dense series keeps the
  renderer's breaks.
- **`dataviz-extract`:** a period named only in a title, legend or note, with no marks drawn for
  it, is caption context - never a row, a gap, or an axis tick.

### Point values placed off the lines, inside the panel

In the 25 September canonical run, case 02 (a horizontal dumbbell) and case 04 (seven lines with
their 1970 values printed) had values sitting on their own lines. `place_on_marks` already keeps
labels off drawn segments, but the scaffold path never calls it: the build model wrote
`geom_text(hjust = -0.15)` in the marks slot, which stamps every value to the right of its point,
onto the line leaving it. `check_chart` passed both.

- **`point_labels()` scaffold layer.** Prints values at points (a line's first point, a peak, a
  dumbbell's ends) and decides each one's spot when drawn: toward the panel's middle, then above,
  below, the diagonals, the outer side, stepping further out when all are blocked - the first spot
  inside the panel clear of the drawn path, the markers and the labels already placed. It takes the
  line's own rows and group; rows whose label is `NA` are not printed but still count as the path.
  Works under `coord_flip`, in the series hue at text contrast like `end_labels()`.
- **`TEXT_ON_MARK` in `check_chart`.** Hand-set text whose box crosses a drawn line, path or segment
  is flagged, with `point_labels()` as the fix. The scaffold's own helpers are not judged by it.
- The build brief names `point_labels()` for values at points and rules out a `geom_text` nudged
  beside a point.

### Label placement no longer walls itself in on line charts

In the 24 September canonical run, case 03 (ten model lines, direct labels) failed all four build
attempts with an empty `RenderSandboxError` - the sandbox killed the render for CPU. Reproduced
locally, one `place_on_marks` call on that chart took 21.5 s, 97% of it in the repel solve.

- **Lines block labels where they are drawn.** `place_on_marks` passed each line's bounding box
  as an obstacle. Ten lines' boxes cover the whole panel, so no label could sit beside its line,
  every label went to the repel solve, and the solve could never settle, running its full 400
  iterations every time. Path marks now block one thin box per drawn segment; other marks keep
  their bbox.
- **The repel solve and the clear-spot search only look at nearby marks.** Both scanned every
  mark on every step. A uniform-grid index now returns just the marks around the label. Case 03
  goes from 21.5 s to 0.8 s with the same placement rules.
- **Placement always returns, overlapping in the worst case.** The job is to produce a chart, so
  a crowded one now gets its best overlap instead of a CPU kill. The repel solve stops at a fixed
  operation budget or as soon as nothing moves; the shrink-and-search fallback shares one budget
  of box checks across all labels, and a label that runs out keeps its spot on the mark with a
  "review placement" warning; the leader-uncrossing pass is capped at three passes. Budgets count
  operations, not seconds, so output stays deterministic. 100 lines x 200 points with a label
  each: 314 s before, 1.3 s now; case 03: 0.1 s.
- **`place_on_marks` never raises on label input.** No transform, or a label whose data position
  is missing, non-numeric or outside a log/sqrt scale, now comes back in a new `unplaced` list
  (`id`, `text`, `role`, `anchor_data`, `reason`) for the builder to draw at its mark; the rest
  are placed as usual. A wrong or ambiguous `mark_id` is listed in `unverified_attachments` with
  a warning instead of refused. A label without `max_width_px`/`max_lines` wraps to the
  annotation width and two lines with a warning. A label with no `id` gets `label-<n>`.

### Coloured subtitle keys read as text and stop tripping the inspector

- **Key words are darkened to text contrast in their own hue.** `scaffold_chart`'s subtitle key
  coloured each series name with its bar colour; a light bar colour (a pale blue, an orange) is
  2.7:1 as words on white. New `color_math.text_ink()` keeps the hue and moves the lightness
  until the words read at 4.5:1; colours that already read are unchanged. `end_labels()` sets
  line names the same way (leaders keep the line's own colour), and the scaffold exposes
  `page_ink(<colour>)` for any other text the slot sets on the page in a series colour.
- **Runs of one subtitle line are not a collision.** ggtext draws a coloured key as abutting
  fragments of one text grob, and our glyph estimates overlapped them by a few pixels, so every
  subtitle-key chart reported `HIERARCHY_TEXT_COLLISION` (high). Fragments of the same frame
  text item on the same line, overlapping by no more than a sliver, are now skipped; text drawn
  over other text, or a title over its subtitle, is still caught.

### The scaffold covers the shapes that sent charts off it

In the 24 September canonical run, cases 02 and 06 were never scaffolded: select wrote prose
("Not applicable: ...") where the plot-data role map belonged, because the frame had no way to
hold a segment drawn between two numbers (02) or a growth rate printed beside a revenue bar (06).
Both then took three extra build calls and shipped the worst label defects of the run.

- **`prepare_plot_data` takes interval and label-measure roles.** `start`/`end` carry a mark
  drawn between two numbers, as read - a missing end stays blank, nothing is derived to fill it,
  and intervals are never aggregated. `labels` carries numbers printed beside a mark but never
  drawn, each as its own column on the observation's row with its own units (`prefix`,
  `suffix`, `signed`) - never a series, never on the value scale. `approximate` carries an
  estimate flag. The roles are written beside the frame as `plot-data.json`. `value` is optional
  when `start`/`end` are given.
- **New tool `default_plot_data_map(columns, rows)`.** A role map read off the table itself -
  mostly-numeric columns are measures, the first is the value and the rest label measures - so
  a harness whose plan returned no usable map stays on the scaffolded path.
- **`scaffold_chart` draws those frames.** Interval frames are scaled and checked between their
  ends; `bar_values()` takes `ymin`/`ymax` for segments that do not start at zero. Each label
  measure gets `fmt_<name>()` from `label_formats` or its own values by the spread rule, and
  `bar_values(aes(..., note = ...))` prints it past the bar's end, after the value, so the two
  never collide. The `marks_brief` says which columns the frame has and how to draw them.
- **Composable regions.** When `recommend_layout(panel_groups=...)` groups name their
  `categories` (one may name none and take the rest), the source draws one native ggplot per
  region - `chart_regions()` - each from its own rows through one `chart_marks(d)`, under one
  page frame reserved once. Regions of one measure share the value range unless the facet scales
  are free. `regions` returns each box on the page for a compositor; `build_chart()` composes the
  same boxes with patchwork. `check_chart` checks each region at its own size.
- **Routing words never stop the scaffold.** `scaffold_chart` reads `x_kind`,
  `identification`, `value_encoding`, `value_labels` and `zero_baseline` the way the routing
  block does (a near-miss resolves, an unknown word takes the default with a warning); a missing
  title is a warning.
- **`check_chart` reports a hand-written chart** as `UNSCAFFOLDED_BUILD` instead of raising.
- **Select, extract and build copy.** The select contract says every chart has a role map and
  how to map segments, printed-only numbers and gaps; `layout_plan.regions` take `categories`.
  `dataviz-extract` keeps one row per observation: a printed-only number is a column on its
  mark's row, a segment carries both ends, an unreadable cell stays empty.
- **Inspection:** `REDUNDANT_COLOUR` counts only the category ticks beside a panel's bars, so two
  series sharing one category in a region of their own are not read as named by every other
  panel's ticks.

### First-pass label placement, contrast and layout fixes from the 22-23 September audit

- **`check_chart` judges text on the geometry actually drawn.** The slot is laid out at the
  delivery size from the sidecar (now recording `dimensions` and `background`), each text box
  from its own glyphs and justification. A value anchored at a bar's end but running outward is
  on the page, not the bar: the old anchor test called case 02's correct outside labels
  green-on-green, and the "fix" moved them onto 1px bars. Contrast is against the surface behind
  the text, fills painted over the page with their alpha, so a 4% projection band no longer
  counts as an opaque fill. Large text (14pt and up) reads at 3:1, as the render inspection
  judges it.
- **`LABEL_ON_WRONG_MARK` matches by observation, not by a number parsed from the label.** Every
  built row is tagged with the observation it draws; a label is wrong only when its box sits on
  another observation's value bar. The old regex read "Q1'24: $70,398" as 1 and sent case 06 to
  stacking. Backdrop tiles are not value marks. The fix names the bars' own position adjustment
  (a dodge for grouped bars), never a stack the plan did not choose.
- **New checks:** `LABEL_OFF_ITS_MARK` (a label drawn lines away from its own observation's
  mark - `position_stack` applied to line labels, case 03), `LOW_CONTRAST_ON_PAGE` (on-fill white
  spilled off a short bar or a line end, case 01's invisible series names), and
  `DECORATION_STRETCHES_AXIS` (a finite backdrop tile that sets the value range and flattens the
  data). `VALUE_NOT_ON_POSITION` compares spans in the value scale's own space, so a log axis no
  longer reads as flat.
- **Scaffold layers that place labels when drawn.** `bar_values()` puts each bar's value inside
  its end in the ink that reads on its fill, or past the end when the bar is too short, through
  dodge, stack and `coord_flip`; `end_labels()` names lines past their last points and spreads
  crowded names apart with leaders by the least total movement. `on_fill_ink()` with no argument
  gives the single-colour ink. The `marks_brief` points the build model at both.
- **Scaffold layout fixes.** The category axis keeps the planned order over the categories the
  marks draw (a layer drawn from a subset reordered case 03's periods), and a facet heading wider
  than its panel wraps to the panel instead of being cut.
- **`recommend_layout` reserves each facet row's heading strip and the frame's edge margin.**
  Case 04's 3x3 grid promised 150px panels and drew 117px. New optional
  `longest_facet_label_chars` gives a wrapping heading its lines; `panel_groups` detail bands
  carry their strips too.
- **Inspection.** Facet strips are captured (a gtable keeps its parts in `$grobs`, so every strip
  was skipped as empty) and a heading cut at its strip is `CELL_OVERFLOW`; grobs that build their
  children when drawn are resolved and measured; mark fills are composited with their alpha.
  `FRAME_PLAN_MISMATCH` now means a panel in the edge margin or running into header/footer text,
  not a panel past the estimated plot area; `TEXT_PLAN_MISMATCH` checks renderer-stacked title,
  subtitle and caption by content inside their band, not at the estimated anchor. Reviews had
  dismissed both as not visible.
- **`place_bar_value_labels`** measures the label's glyph advances (`font_family`,
  `font_weight`, optional) instead of counting characters, and uses the extent that runs along the
  bar: width on a horizontal bar, line height up a column.
- **`recommend_labels`** returns `name_index` per series: the series name is printed once, at the
  line end; the other chosen points carry the value alone.

### `dataviz-eval` judges publishability; `dataviz-critique` stops protecting furniture

- **`dataviz-eval` asks whether the chart could be published, read at display size.** On the
  canonical run the reviewer caught about 5 of the 33 issues in the maintainer's notes and
  recommended the opposite on about 10: keep the extraction caveats, add a legend back, keep an
  empty axis title, don't change the canvas. The causes were in the rubric: fidelity framed as
  keeping the source's qualifications and provenance, a "do not remove legends, axes, sources"
  calibration rule, a blockers-only render check, and the creator's choices read as a change
  contract. Eval now runs a publishability sweep on every artifact: copy speaks about the data
  and never the chart's making (new code `F4`), the eraser test on every axis title, value axis,
  legend and note, type judged at display width rather than native pixels, canvas shape against
  content, and series separable without hue alone. It lists every Fatal and Major finding instead
  of one, `Send` means none remain, and only user-stated constraints bind. Gate names, verdicts
  and the report shape are unchanged, so `case_manager.py` still parses it.
- **The sweep is a forced 10-item element walk** (title against the source title, subtitle,
  notes, each axis, legend, smallest text at display width, canvas and panel shares, the two
  most similar series colours, label placement, data against source), one line each, `clean`
  or findings. Without it sonnet stopped at the copy problems. Validated with sonnet on the seven
  annotated canonical cases: recall of the maintainer's notes went from about 5/33 (site run) to
  about 17/33, with opposite recommendations down from about 10 to 1. Haiku cannot run this
  gate: it confused images across cases and invented text sizes.
- **`dataviz-critique`** gains the production, less-is-more and display-size lenses. The source
  inventory no longer keeps source notes by default, "missing axis labels" became "unrecoverable
  units", and unprinted values are measured from mark geometry instead of flagged as approximate.

### Two leftovers from the canonical fix plan

- **`check_chart` flags `VALUE_NOT_ON_POSITION`.** A slot that builds but leaves the value off
  the value axis (case 02's flat slopegraph: `y` a constant, the value only in the labels) now
  gets caught. The check reads the built plot, not the code: when the non-text marks reach less
  than half the data's value range along the value axis, it reports the deviation with the fix
  "map y = value". Matplotlib reads the same thing from the drawn artists. It is skipped for
  colour-encoded values (heatmaps). The scaffold record now carries `value_encoding`.
- **`recommend_colours` takes `available_source`.** Brand and prompt colours are spent first,
  as given, and generation only fills a count shortage (a short brand set now keeps its own
  colours in the first slots). A proposed set or source-extracted hues are a prior: a slot takes
  a pool colour only when it reads on the background and passes `validate_palette`'s
  distinctness and CVD tests against what is placed; otherwise the tool generates one that does.
  Case 01's green/teal pair now comes back as green/pink. The default pool is unchanged.
  Grayscale stays a report, since even Okabe-Ito fails it at three series.

### Geometry fixes from the canonical run (Phase 4)

- **`place_on_marks`: values at the ends of an interval go outward.** A `data_label` whose
  point is the first or last vertex of a path mark (a dumbbell, a range bar, a line's start or
  end) parks left of the start and right of the end of a horizontal run (below/above for a
  vertical one), centred on the row and clear of the dot there - not with its box corner on the
  point, which put both labels below and to the right. `recommend_text_placement` honours a
  `placement` side on a `data_label` the same way. ggplot `geom_segment` segments now export to
  the render metadata as two-point paths, so a dumbbell drawn with segments is recognised.
- **`recommend_layout`: band heights follow content; the image aims at the delivery aspect.** In
  a `panel_groups` stack a band of discrete rows takes its rows plus the axis expansion instead of
  being floored to the same letterbox height as every other band, so a one-bar overview above a
  four-bar detail gets about a third of the height, not half. A continuous band is capped at a
  single chart's plotting height so a wide stack does not blow one line up into a poster. The
  column count is the tool's call for groups too (declared `ncol`/`nrow` are dropped), chosen
  against the new `target_aspect` input - the source image's width:height when repairing,
  default the delivery profile's aspect - which replaces the square `TARGET_IMAGE_ASPECT`.
- **Annotations are a smaller role and sit inside the panel.** `FONT_PT` gains a `label` role
  (series names and values, at the axis size) and `annotation` drops a step below it. The
  scaffold writes `label_size` from `label` and a new `annotation_size`, and reserves end-label
  room at the label size. `chart-annotations` now says an annotation sits in the panel's
  whitespace with no margin strip reserved for it; only text past the data's far end gets room.
- **Category labels wrap tighter.** The y category band cap drops from 35% to 20% of the panel
  width, so long names wrap into more, narrower lines.
- **`recommend_colours`: generated colours take a hue of their own.** When a short pool is filled
  out, the generator maximises the hue gap to every placed colour (up to the even spacing for the
  series count) before lightness separation, so it no longer adds a second shade of a hue already
  in play.

### Tables get conditional formatting, and the renderer actually draws it

Review of the selector outputs: tables never came out with data bars, shading or sparklines.
The planner accepted a `treatment` but only echoed it back; both table constructors drew plain
centred text and dropped it. The prompts also let a weak model default to plain text.

- **`recommend_table_layout` resolves treatments** (new `dataviz_mcp/table_treatment.py`).
  `treatment` is one object or a list, so a table can combine row-wise shading, a sparkline
  column and a focal row. Each item names `kind` (bar/shading/sparkline/emphasis), `columns`,
  optional `rows`, `scope` (column/row/table), `higher_is_better`, `scale`, `midpoint`, `domain`,
  `baseline` and colours. Columns may carry raw `values` (lists for sparklines); otherwise
  numeric display strings are parsed. The tool computes every scale, fill, text ink (eased
  until it clears 4.5:1), bar extent and sparkline point into `cell_styles`, reserves graphic
  width, and returns `col_align` so numbers are right-aligned. `dot` is removed.
- **Both constructors draw the plan.** The R constructor and the Python fallback apply
  alignment, heat fills, bold/tinted focal cells, data bars trailing the number and sparklines.
  Both also draw a single rule under the header. The table inspection captures all of these as
  marks and series.
- **`TREATMENT_NOT_DRAWN`.** `render_table_from_plan` passes the planned fill/bar/sparkline count
  to inspection, which fails a render that is missing any.
- **Untreated-numbers warning.** The plan warns (and lists `untreated_numeric_columns`) when
  comparable numeric columns are left as plain text.
- **Chat tables assume an 800 px display with a 12 px text minimum** unless `delivery` says
  otherwise, so an over-wide table no longer ships with text that shrinks below legibility.
- **Skills and stage prompts.** `karthik-table-style` makes a formatted table the default for
  comparable numbers, with a decision sequence (which cells compare, bars vs shading by room and
  density, direction, sparklines for ordered sequences, focal row, summary column). The select
  stage prompt now carries the dense-matrix table rule; build draws through
  `render_table_from_plan`; execution treats a dropped treatment or an unformatted comparable
  table as a defect. `dataviz-selector` keeps a handful of ranked values as a labelled bar chart
  rather than a table.

### Chart source scaffolded from the plan; the model writes only the marks

The canonical run showed weak build models getting settled mechanics wrong - tiny fonts, axis
titles nobody planned, a value axis the direct labels already replaced, hand-picked hues,
`limits = c(0, 100)`, one tick per month - and flagged defects shipping anyway. Rewriting the
model's code afterwards was rejected: the shipped code would contradict itself. So the source is
now split by construction.

- **New `scaffold_chart` tool** (`dataviz_mcp/scaffold.py`). Writes the ggplot2 `.R` or
  Matplotlib `.py` source from the plan and the existing tool results: data load and typing
  (`x_kind: date` parses time labels to real dates with the renderer's own breaks; a period range
  such as `2010-14` keeps the axis discrete), `fmt_value`, `palette`/`ink`, value scale (limits
  only for `zero_baseline`), facet grid, titles as `reserve_frame` wrapped them, axis titles only
  where declared, fonts, margin, theme, legend only for `legend`, a coloured subtitle key for
  `subtitle_key`, `coord_flip` with top-down category order for horizontal charts, panels drawn
  with `clip = "off"`, right-margin room for end labels, and the value axis dropped once
  `value_labels` reach the redundant-axis floor. One `chart_marks` slot is left for the model;
  the scaffold's scales, labs and theme come after it, so an override there loses.
- **New `check_chart` tool.** Restores edited scaffold regions and checks the slot on the built
  plot: `BUILD_ERROR` (a value on a discrete position fails the continuous value axis - the
  flat-slopegraph bug), `MARKS_NON_LAYER`, `GEOM_LABEL`, `COLOUR_NOT_IN_PALETTE`,
  `COLOUR_UNMAPPED`, `TEXT_TOO_SMALL`, `LABEL_ON_WRONG_MARK` (a printed number on a bar whose value
  it is not), `LOW_CONTRAST_ON_MARK` (text on a bar below 4.5:1 against its fill; the scaffold writes
  `on_ink` / `on_fill_ink(series)` from the palette with the `place_bar_value_labels` rule, now
  shared as `color_math.better_ink`), `STACK_ORDER` (segments not in series order from the baseline; the scaffold defines
  `stack` / `stack_mid` and a Matplotlib `stack()` helper so bars and labels share one position), `VALUE_LABELS_MISSING`, `MARKS_SLOT_MISSING`. Returns a numbered `fix_list`.
- **Select routing block** gains the scalars the scaffold reads: `identification_strategy`
  (moved out of `design`), `x_kind`, `value_labels`, `zero_baseline`, `value_encoding`. The
  handoff parser accepts closed-word and count keys leniently.
- **Stage prompts.** Select decides the scaffolding as scalars and leaves axis titles empty unless
  needed. Build writes only the slot, positions labels with the marks' own stat/position, and
  runs `check_chart`. Execution runs `check_chart` first, routes scaffold-owned defects to select,
  and skips the correction when nothing is found.
- Skills updated to match: `karthik-data-visualization`, `dataviz-construct`, `dataviz-execution`,
  `dataviz-selector`.

### Reader-facing copy: no hedges on the chart, subject kept in the title, numbers rounded before they are written

The canonical run (cases 01, 02, 04, 05, 06, 08) put "the source doesn't define...", "reconstructed",
"approximate" and "not shown" on nearly every chart. The cause was in the contracts:
three stage prompts told the model to surface an unverified check "as a chart footnote", and the
copy had a `footer` slot to put it in.

- **Limitations go only to the run report.** `stage_contracts.py` routes unknown checks to
  `open_issues` / `residual_limitations` and says they are never drawn. `public_copy` loses `footer`.
  `caption` is now the diagnose stage's new `source_inventory.printed_caption`, copied verbatim, or
  empty. The model never writes one. Unused copy fields are left blank, because weak models filled
  them with "(none - ...)" notes that build would print. The guardrail preamble no longer tells
  the model to label inferred values "approximate" in chart text. Matching wording was removed from
  `chart-annotations`, `dataviz-execution`, `dataviz-idea-critique`, `dataviz-eval`,
  `dataviz-critique` and `karthik-data-visualization`.
- **Subtitles are optional** and must add a fact the title doesn't carry (a second finding, the
  unit or base, a colour key). The "real caveat" allowance is gone.
- **The headline keeps its subject and scope noun** (what is measured, for whom, where, when),
  stated as a general rule in the insight prompt, `karthik-evidence-builder` and `chart-annotations`.
- **`recommend_precision` gains unit scaling.** New `unit_multiplier` input. Each preview row now
  carries a `compact` form (`70.4B`), plus `compact_suffix` and `compact_step`. The unit steps down
  when the smallest value would read as a leading-zero fraction of it. The source's own digits are
  now a hard ceiling in the spread path too: integer shares stay integers, never `38.0`.
- **Numbers in the title are formatted before insight writes them.**
  `precision.number_formats(columns, rows, unit)` turns the recovered table into a markdown
  formats block for the driver to hand the insight stage. It reads the scale from column headers
  or the data table's new `unit` field ("$MM"). The insight prompt says to copy those formats, and
  falls back to the spread rule when no block is supplied.
- **Series identity: `design.identification_strategy` is now a closed route**: `direct_labels`,
  `subtitle_key`, `axis` or `legend`, with `legend` last. `subtitle_key` writes the series names
  into the subtitle in their colours (ggtext `element_markdown()`; Matplotlib `TextArea` runs in an
  `HPacker`). `reserve_frame` measures that subtitle without its markup, and `probe_renderers`
  reports `ggtext`.

### Long horizontal-bar category labels wrap to a capped band instead of eating the panel

Long category names on a horizontal bar's y-axis (ranked entities, department/model names) grew
the left margin without bound, pushing the marks into a thin strip on the right - the mirror of
the crowded x-label case, but where vertical bars already wrap their tick labels, horizontal bars
had no equivalent. Fixed the same way titles and x-labels are: cap the band and wrap the overflow.

- `recommend_layout` now caps the y-axis label band at `Y_LABEL_BAND_MAX_FRAC` (~a third) of the
  panel width and returns `wrap_y_labels_chars`, the per-line character budget for the category
  factor (`str_wrap(labels, width = wrap_y_labels_chars)`). The overflow becomes stacked text rows
  in a taller slot rather than a wider margin, so the plot panel keeps the width. `0` means the
  names fit and no wrap is needed. Both the single-chart and `panel_groups` paths apply the cap.
- The general principle - *a category-label band never consumes unbounded cross-axis space; wrap it
  to a capped band and spend the overflow along the axis it stacks on* - is stated in
  `karthik-data-visualization` and `dataviz-execution` (both `claude/` and `codex/` copies), so it
  reads symmetrically for x- and y-axis labels rather than as a horizontal-bar special case.
- Updated `docs/mcp.md`, `docs/skills/dataviz-execution.md`, and the layout unit test to the new
  wrap-not-grow contract.

### Label crowding resolved pre-build, not repaired at the execution gate

Makers were treating the measure-then-place pass as optional cost ("only label-stamping charts
*pay* for the measure render") and stamping every label raw on the first render, so crowding -
merged detail entries, annotation clusters, right-third pileups - only surfaced at the execution
gate and got patched by eye. Moved the decision ahead of the render and made it non-optional,
the same way the canvas and frame already are.

- The measure-then-place pass (ruler render -> `place_on_marks`/`recommend_text_placement`) is now
  **mandatory before the delivered render whenever more than one data-glued label or annotation can
  share a panel region** - the structural condition that makes a collision possible, read off the
  design's own labels. Not eyeballed, and not gated on a hardcoded label count: the tool's own
  collision count at the design's anchors *is* the density threshold (below it nothing moves and
  the pass is near-free). Only a chart with at most one data-glued label and no annotation skips it.
- A delivered first render that stamps multiple collidable labels raw is now a **skipped-tool
  violation**, the same class as a hand-built dataframe or a skipped `recommend_layout`. The
  execution gate reads crowding-with-`placements: not_supplied` as that skipped pass and routes it
  back through the tool rather than nudging by eye.
- Updated `dataviz-construct`, `karthik-data-visualization`, and `dataviz-execution` (both `claude/`
  and `codex/` copies, kept identical) plus `docs/skills/dataviz-construct.md`.

### `dataviz-selector`: seven form-selection fixes from chart-review feedback

Reviewed 35 annotated selector outputs (Karthik's per-chart recommendations) and reconciled the
skill to them. Both `claude/` and `codex/` SKILL copies (kept identical), the selection-prior
reference, README, and `docs/skills/dataviz-selector.md` updated.

1. **Cold selection softened.** Cold now means the source form gets no *bonus*, not a *penalty*.
   A defensible source form is kept; replace only when the new form is clearly more legible for
   the message - no lateral swaps (bars ↔ slopegraph ↔ dumbbell, one composition form for another).
   The over-aggressive "no keep-it shortcut" language was driving lateral replacements that
   improved nothing.
2. **Conditionally-formatted table as a first-class form** for dense entity × metric/period
   matrices where both lookup and overall pattern matter - in-cell data bars or heat cells, not a
   faceted bar grid / dot-plot matrix. Same-unit columns no longer argue against it. Normalization
   direction (row/column/matrix) and diverging-vs-sequential scale specified.
3. **Pie/donut exception:** allowed only for a single snapshot composition of a genuine 100% whole
   with ≤3 parts. Still excluded for many slices, precise comparison, ranking, or trend.
4. **Two-point, single series → two labelled bars**, not a slopegraph. Slope/dumbbell need multiple
   categories/series to cross.
5. **Paired bars vs dumbbell:** magnitude-of-each-group reading → paired bars with direct labels;
   dumbbell reserved for when the gap/change itself is the message.
6. **Semantic orientation:** height/elevation/depth-like measures → vertical bars even when
   horizontal labels would fit; label-fit decides only for direction-neutral measures.
7. **Focal emphasis is weight + draw order,** not colour alone: focal series first/on top and
   heavier, context muted behind.

### `dataviz-execution` + `chart-annotations`: execution fixes from the same review

The same 35 reviews flagged recurring *execution* defects on charts whose form was already right.
Fixed in the post-render gate and the annotation-wording skill (both `claude/`+`codex/`, plus docs):

- **dataviz-execution:** a clipping title/subtitle wraps to the frame (not endless canvas growth);
  crowded axis tick labels are thinned/rotated/reformatted and shown equal-spaced on an ordered
  axis; a boilerplate hedge subtitle ("not specified / not causation / approximate") fails the
  eraser test; an inverted value/ordered axis is called out as a graphical-integrity defect that
  routes back rather than getting polished.
- **chart-annotations:** new rule - a subtitle carries a claim or a genuine caveat, or it is
  omitted; never a stock disclaimer of what the data does not say. Genuine limitations move to the
  source line, worded as a fact. Added to the common-mistakes table.

### `prepare_plot_data`: accept wide value columns (multi-series melt)

`value` now takes a list of source columns as well as a single column. A wide frame - one
value column per series (e.g. one per model) - names those columns as a list, and each melts
into a long-format series whose label is the column name. This routes dense multi-series
charts through the same mechanical, coerced, canonically-ordered path as everything else,
so the maker no longer hand-builds the frame inline (where the ≈-string and wrong-hand-typed
value bugs lived).

- A value list and an explicit `series` column are mutually exclusive - the wide columns
  already define the series; passing both raises.
- Series order defaults to value-column order and honours an explicit `series_order`.
- Single-element list behaves exactly like the scalar form.
- Contract (`stage_contracts._PLOT_DATA_MAP`), server signature, and skill/docs prose updated.

### `recommend_layout`: choose columns, resize the whole image, never squash a slot or panel

Both overflow branches used to clamp `height = max_h` (and width to `max_w`) and hand back
slots/panels scaled below their own floors - a sub-floor thumbnail returned as a clean fit,
with the truth buried in a warning string a weak maker skips. Three fixes:

- **No squash on either axis.** Nothing is ever scaled below its legibility floor to force a
  ceiling fit. When the content needs more room than the profile, *both* width and height are
  grown - the whole image is resized up - so every slot keeps its density and every panel keeps
  `MIN_PANEL_H`.
- **Grid is chosen to make the whole image square-ish.** For each candidate row count the
  chooser takes the tightest column count (`ceil(n/nrow)`, so the grid stays compact with no
  empty sprawl) and keeps the grid whose *actual* image aspect - built with panels at their
  floors, chrome included - is closest to `TARGET_IMAGE_ASPECT` (1.0). Feeding each panel's own
  floored shape in is the point: tall panels (many y-rows) take more columns so the image is not
  a narrow tower, wide/short panels take more rows. It finds exact-fit shapes (e.g. 24 tall
  panels -> 12x2) that a plain `round(sqrt(n·ratio))` skips.
- **Structured `fit` verdict.** Both paths return `fit = {status (ok/over_ceiling), legible,
  over_width, over_height, required/ceiling dims, min_panel_height_px, min_panel_floor_px,
  directives}`, where `directives` are ranked machine-readable actions (`reduce_slots`/
  `reduce_panels`/`split_pages`/`drop_group`). A weak maker cannot skip a boolean the way it
  skips a sentence, and a harness gate can branch on `status` and `over_width`/`over_height`.

- **Returns resolved house fonts.** Now that the canvas resizes at this step, `recommend_layout`
  returns `font_pt` - the canvas-scaled house sizes per role (title/subtitle/footer/caption/axis/
  annotation), resolved for the *final* canvas so they equal exactly what `reserve_frame` will
  use, and reserves its text bands at those scaled sizes (a small fixed point between font scale,
  band height and canvas height, iterated to convergence) so the height stays honest on a large
  or grown canvas instead of under-reserving at the flat base 16/12pt. On-mark value labels stay
  the separate slot-driven `recommended_data_label_pt`. Note: `recommend_layout` never *resizes
  by* fonts - growth stays count-driven and per-panel type stays at its legibility floor.

`dataviz_mcp/layout.py`; docs (`docs/mcp.md`, `dataviz_mcp/README.md`) and tests updated.

### New skill `karthik-r-code-style`: R code layout

LLM-generated R comes out on long horizontal lines - a whole pipeline on one line, a
`summarise()` with six arguments crammed between one pair of parentheses. Karthik writes R
broken vertically so each step is its own line and a chain can be run top to bottom while
exploring. The new skill encodes that layout, derived from his 2023-onward tidyverse files:
one pipe (`%>%` or `|>`) per line, pipelines right-assigned into a name with `->`,
multi-argument calls expanded one argument per line with the closing bracket on its own line,
ggplot layers broken with `+` at end of line, and 2-space nested indentation with modern
comma/operator spacing. It is scoped to layout only; idiom choice and notebook structure stay
in `karthik-r-analysis-style`, and the two apply together for a notebook. Shipped in the repo
`<skill>/{codex,claude}/SKILL.md` format with a folder README and `docs/skills/` page; README
skill list, tree, and install paths updated (skill count 22 -> 24).

### Extract: read values by regime, interpolate positions instead of eyeballing

The extract step's entire method was one line - "read the numbers off the image with judgment"
- which asks the model for an absolute magnitude straight from pixels, the read models are
worst at (biased toward round numbers, worse on a log axis). Reads now split by whether the
source prints a value. A labelled cell is transcribed literally, glyph by glyph, and taken as
the value - the only real lever on misread numbers. An unlabelled cell is not eyeballed: name
the two nearest printed ticks that bracket the mark and the fraction between them, and
interpolate. Bracket-and-interpolate is a read weak models do reliably, stays local so scale
error does not accumulate, and needs no special reasoning for a log axis.

- **New MCP tool `read_marks_from_anchors`** (`dataviz_mcp/mark_read.py`, registered in
  `server.py`): the arithmetic half of a position read. Input `marks` (`{key, lo, hi,
  fraction}`) plus a `linear`/`log` `transform`; returns raw interpolated floats (rounding
  stays a `recommend_precision` decision) with non-silent warnings for far-out fractions and
  unusable brackets. A fraction just outside [0,1] is honoured as a short extrapolation (a
  series minimum below the lowest gridline, a labelled peak above the top one), not clamped, so
  the min/peak points a weak model reads with a negative or >1 fraction survive. Model does the
  perception, code does the scale math. Unit-tested in `dataviz_mcp/tests/test_mark_read.py`.
- **`dataviz-extract`** (claude + codex SKILL.md, `docs/skills/`): replaced the single
  "read with judgment" line with the two-regime read method; the tool is the normal path for
  unlabelled cells, with a by-hand fallback only when the MCP server is absent (consistent with
  the other required-when-present advisors). Label-identity rules unchanged.
- **`_REPAIR_DIAGNOSE`** contract prose updated to carry the same read method into the repair
  pipeline. No schema change - recovered values populate the existing `data_table` rows.

### Construct: mechanical settings emit through one owner and one translator

A weak-model build crashed the first render on `plot.margin = margin(36, 36, 36, 36, unit = "px")`
- `grid` has no `px` unit, so `theme()` threw before the plot was drawn - even though a later layout
block already carried the correct `36 / 144` inch conversion. The source set `plot.margin` twice
(theme block and layout block) and the model filled the two with different expressions, one invalid.
Both are determinism failures at the mechanical-emission step, the same class already handled for
colour, precision, and the plotting frame: the decision belongs to the model, the emission should be
made incapable of the crash. Fixed as generalized build guidance, not the specific case.

- **`dataviz-construct`** (claude + codex SKILL.md, `docs/skills/`): new section "Mechanical settings:
  one owner, one translator, the renderer's own units". Three rules - set each property exactly once
  (a duplicated owner is where the model hedges and one copy is wrong); never hand-write a unit the
  renderer lacks (convert a resolved pixel size to the renderer's real unit once, `n / dpi` inches, and
  keep raw `px` off every path); emit a prompt/source-varying theme as values fed through one small
  parameterized translator function rather than forty lines of retyped renderer mechanics. Where the
  harness pre-supplies the translators build calls them; otherwise build defines the one translator and
  still keeps a single owner per setting.

### Extract: values are estimable, labels are read-only

Weak-carrier dry run (Haiku 4.5) on a benchmark bar panel exposed a silent failure: the model kept
every axis value but fabricated nearly every series **name** - inventing plausible ones to fill the
category slots, and normalising the rest toward well-known models its prior expected. The chart came
out clean and said something false, and a geometry-only execution gate cannot see it. Fixed in the
producer (`dataviz-extract`), not by adding a name-validating reviewer: the skill's forceful "no gaps /
never shrink the count / every cell must exist" language is about count and values, and a weak model
over-generalised it to identity.

- **`dataviz-extract`** (claude + codex SKILL.md, `docs/skills/`): draws the line the skill left
  implicit - a cell **value** may be estimated (a reading within a known scale); a **label** (category
  name, series name, axis tick) is read-only text, read off the image or carried as an explicit
  placeholder tied to its position (`series 4`, `[unreadable]`, `[partial: "GP…"]`). Two banned moves:
  gap-filling a plausible name from the headline/neighbour, and normalising an unfamiliar name toward a
  familiar one the prior expects. A confident wrong name is worse than a blank one.
- Validated by pixels on the weakest carrier, same panel: 22/22 fabricated -> 0/22, all honest
  placeholders, Haiku explicitly declining to round to Claude/GPT/Gemini.

### Prepare the plotting frame mechanically; split copy out of the design blob

Downstream harness audit: too many Build failures, in recurring classes - reversed category/value
associations, internal helper columns leaking in as plotted series, and copy/wording mismatches.
These are determinism failures a weak build model makes when it hand-builds its dataframe and rewords
its copy inline, so the fix removes them in code rather than adding more instructions to the Build
prompt. Layout geometry was already covered by the forward-geometry tools; that class stays a harness
integration matter, not a contract gap.

- **`prepare_plot_data`** (new tool, `dataviz_mcp/plot_data.py`): a deterministic tidy-frame builder.
  Takes a role map (which column is category/x, value, series, facet) plus the data (a `dataset_path`
  or a repair's inline `columns`/`rows`) and emits one long-format `plot-data.csv`. It keeps **only**
  the mapped columns - a helper column cannot become a series - and writes an explicit `order` column
  pinning one canonical order shared by marks and labels, so a stamped value cannot land on the wrong
  category. Duplicate `(category, series, facet)` keys need an `aggregate`; a duplicate with none is an
  error, not a silent pick. Stdlib `csv` only.
- **`stage_contracts.py`**: `select` now carries a `plot_data` role map; `build` records the
  `plot_data_path` it loaded (absence on a tabular chart is a skipped-tool violation the execution gate
  reads); `insight` carries a `data_source` (a dataset path, or the recovered table) threaded to the
  tool via the stages that already read insight. The tool is the fourth decide-at-select /
  resolve-by-tool / apply-at-build mechanical resolution beside colour, precision, and the frame.
- **`design.public_copy`** replaces the prose `copy_and_context` blob: title (the insight headline
  claim, verbatim), subtitle, axis titles, direct labels, and annotation wording as discrete frozen
  strings - so copy is finalized before sizing and a copy-only defect is corrected on its own instead
  of re-running the whole build.
- **`dataviz-construct`** (both copies), `docs/mcp.md`, `docs/skills/dataviz-construct.md`: document the
  new mechanical resolution and the copy/code/metadata split.

### A sparse 5-bar repair exposed six defaults tuned for the wrong case

A before/after of a 5-food calorie bar chart came back flipped to horizontal for no reason, with a
numeric value axis and a categorical axis title that direct labels made redundant, 11pt type on a
canvas with acres of space, every value floating outside its bar, and a subtitle carrying only
caveats. None was a single bug: each was a default tuned for a many-category, long-label, time-trend
chart, fired mechanically on a small nominal ranking where every one is backwards. Fixes make each a
computed, generate-stage decision - general principle only, no case-specific counts or the example.

- **`dataviz-selector`** (both copies): ranking no longer defaults to horizontal bars. Orientation is
  a reasoned call from label-width-vs-slot (`recommend_layout`'s new `bar_orientation`): short labels
  that sit flat keep bars vertical, labels too wide for their slot go horizontal (rows). Hand fallback
  when no tool: do the longest labels fit horizontally under the bars?
- **`recommend_layout`** (`dataviz_mcp/layout.py`): returns `bar_orientation` + `bar_orientation_reason`
  for filled marks, and a `recommended_data_label_pt` sized to the slot each mark has (sparse bars →
  larger values), so on-mark type never falls back to a fixed small size.
- **Font sizes are canvas-derived, not constants** (`layout.house_font_pt`, wired into `reserve_frame`):
  the house per-role sizes scale with the canvas diagonal (floored at the base, capped so a poster
  doesn't shout); explicit `font_pt` overrides still win. This is why 11pt landed on a 1200px canvas.
- **Redundant value axis is a build-time eraser keyed to the key points, not every mark**
  (`dataviz_mcp/inspection.py`, `karthik-data-visualization` both copies): on a zero-baseline encoding
  two labelled anchors fix the scale, so the numeric axis is redundant once the extremes/focal/endpoints
  are labelled - the contract path no longer requires the declared set complete. Decide it at build
  (don't draw the axis); the render check is the safety net.
- **No approximation glyphs on exact values** (`dataviz-precision` both copies; `_looks_numeric`
  tolerance): a plotted datum held precisely is labelled `610`, not `≈610`. The `≈` fakes uncertainty
  and also defeated the redundant-axis check (tick text no longer matched the mark value), keeping the
  axis it should have retired.
- **Bar value labels default inside the bar** (`karthik-data-visualization` both copies): inside at the
  value end, out only when the bar is too short to hold the label (computed per bar); colour follows the
  surface - inverted against the fill inside, against the canvas outside - so no value fails contrast.
- **New `place_bar_value_labels` tool** (`dataviz_mcp/text_fit.py` + server): given each bar's
  `bar_length_px` and `fill`, returns per-bar `inside`/`outside` and the text colour chosen by WCAG
  contrast against the surface it lands on - the deterministic producer for the rule above.
- **The execution gate now judges an on-mark label against its mark fill, not the canvas**
  (`dataviz_mcp/inspection.py`): a value printed inside a coloured bar is scored against that bar's
  fill, so white-on-mid-blue (3.5:1) is flagged instead of sailing through a background-only check.
- **Validated cold on sonnet + haiku** rebuilding the same fries chart from the updated skills/MCP.
  Both produced clean charts (axis/legend/gridline/subtitle all correctly dropped, values inside,
  reasoned orientation). Haiku defaulted a value label to white on a mid-blue fill (3.5:1) - which
  drove the two fixes directly above: the stronger "never default to white" prose and the gate's
  against-fill contrast check.
- **A subtitle only when there is a second message** (`karthik-data-visualization` both copies): a
  static snapshot/ranking gets no subtitle; units, denominator, and scope caveats go to the caption/
  footer, never a manufactured subtitle.
- Regression tests: contract-path redundant axis with partial labels, and redundant axis seen through an
  `≈` glyph (`test_render_inspect.py`, two new fixtures). Full suite 280 passing.

### Stacked bars kept out of fidelity: justify a form by the reading, not by faithfulness

A repair of a dense multi-category stacked bar (per-series composition shifting over many periods)
pulled one series out as its own line - a real improvement - but kept the crowded stack for the rest,
defending it by "it keeps all the categories" and "it beats a table". Neither test asked whether a
reader could actually trace the per-category changes the chart exists to show; the interior bands
have no common baseline and can't be followed. The pipeline had converted source features (category
count, that it was a stack, the grain) into obligations, then checked the plan against itself instead
of against the original problem. Fix makes form justification **affirmative** at the producer and a
trip-wire at the pre-render gate. General principle only - no case-specific counts, grain, or domain.

- **`dataviz-selector`** (both copies + `docs/skills`): the "One chart, one main job" guardrail now
  requires, per message, a named comparison and the visible element a reader traces it on at delivery
  size - a form passes only when that trace survives. Source features (categories shown at once,
  stacking/faceting, grain, series set) are properties of the old picture, not requirements; they are
  honoured by preserving the data and messages, never the form. Two justifications are inadmissible:
  "it keeps all the categories" (confuses keeping data with keeping a form) and "it beats a
  [table/pie/worse form]" (a strawman). Cold-selection note in docs carries the same rule.
- **`dataviz-idea-critique`** (both copies + `docs/skills`): the EXPRESSION question now rejects a
  form defended by fidelity to the source or by beating a worse alternative, and names this as the
  pipeline ratifying its own plan instead of testing whether it repairs the original problem. A
  per-series/per-category message on an untraceable element (interior stack band with no common
  baseline, colour matched across distant marks) routes to `select` with `revise`, naming the message
  whose comparison fails.

### Source tooltips and boxed text: keep the information, drop the box

A phone-screenshot redesign kept a source tooltip - a floating "4:16/km" readout - as an output
element. Diagnose flagged its content as required, select carried the whole box into the rebuild,
and the correction moved it inside the canvas straight across the heart-rate line; execution had to
override the inspector's zero-collision report to catch it, and it shipped `best_available` on a
still-revise verdict. The floating box was never worth keeping; its value was worth keeping only if
that mark carried the point. Fix encodes the general rule at the two decision points, plus a standing
rule that on-chart text is freestanding. General principle only - no case-specific triggers, numbers,
or the source app.

- **`chart-annotations`** (both copies + `docs/skills`): a source image's tooltip / hover readout /
  crosshair / selection popover is **not an output element**. The box always goes. Its value is
  usually just an incidental hover artifact, so judge it as any direct label: keep it **only if that
  mark carries the point** (then as a direct label anchored to its datum, under the usual restraint),
  otherwise drop the value too. Preserving the box is never the goal, and even preserving its value is
  a judgment, not a default; a reproduced overlay floats untethered and lands across the marks it
  describes, so a label that obstructs a line or point is a defect even when a collision check reports
  it clear.
- **`chart-annotations`** (both copies + `docs/skills`): standing rule under Visual weight - on-chart
  text is **freestanding, never boxed** (no fill, border, shadow, or bubble). `geom_text`, never
  `geom_label`; if text won't read against the marks behind it, move it into whitespace or lift its
  weight, don't stamp an opaque panel over the data. Two new Common-mistakes rows.
- **`dataviz-selector`** (both copies + `docs/skills`): the Prompt-precedence bullet now names a
  source-UI overlay as chrome, not a chart element - carry its value as a direct label, never
  reproduce the floating box.

### Truncated-bar baseline: hardened producer, hard trip in the gates

A repair let a bar chart of country heights keep a non-zero (5-foot) baseline, so the shortest
country rendered as a zero-length bar. The zero-baseline rule already existed in `dataviz-selector`
("Bars start at zero"), but it was rationalized around at every stage - the plan called the
truncated baseline "meaningful", the idea gate endorsed that as "avoiding misleading truncation",
diagnose carried the source's zoomed range forward as context to preserve, and execution treated
the geometry as a bounded-edit preservation constraint. No stage tripped. Fix hardens the producer
and turns the rule into a non-gameable gate check. General principle only - no case-specific
triggers or numbers.

- **`dataviz-selector`** (both copies + `docs/skills`): rewrote the graphical-integrity bullet.
  A length encoding's baseline is the quantity's zero by construction, not an editorial choice;
  calling a non-zero baseline *meaningful* / *natural* / *contextual* / *the interesting range* is
  the tell that it is being truncated, not a defense. Names the escape hatch: small variation on a
  large common level goes to a **position** form (dot, dumbbell, slope) whose scale may zoom -
  never a bar starting above zero.
- **`dataviz-idea-critique`** (both copies): the EXPRESSION question now trips **fatal** on a
  length encoding whose baseline is not zero, however the plan justifies it, and states the check
  is never tradeable against preserving the source's "context". Routes to `select`.
- **`dataviz-brief`** (both copies): a magnitude scale or baseline is **never a keep-note**. A
  source whose bars/areas start above zero is defective; its baseline is dropped, not preserved.
- **`dataviz-execution`** (both copies): a graphical-integrity failure visible in the pixels
  (a length mark off its zero) is an idea defect that no `bounded-edit` scope shields - widen and
  route back.

### Log vs linear axis: a computed, advisory recommendation

Log axes were being chosen (or retained) by model instinct - no skill computed the spread and
nothing recommended the transform. Added a deterministic advisory tool plus selector wiring.

- **New MCP tool `recommend_scale_transform`** (`dataviz_mcp/scale_transform.py`). Computes the
  positive dynamic range, orders of magnitude, and quartile-skew reduction under logging, and
  returns a graded `strength`/`confidence`, the `transform` scalar the builder branches on,
  signals, rationale, and caveats. Log-only: with non-positive values it returns
  `applicable: false` and notes symlog/log1p exist rather than recommending them. Bars/area
  (`encoding="length"`) never get log - length needs a true zero. Continuous strength, no
  hardcoded regime table.
- **Selector wiring** (`dataviz-selector`, both copies + `docs/skills`). New "Log vs linear axis"
  guardrail: for a continuous position axis, call the tool and treat the result as one input, not
  a verdict - override for the prompt, audience, or clarity, and record the chosen scale (plus any
  override reason) in the plan, the way brand overrides a colour recommendation.
- Registered in `server.py`; docs in `docs/mcp.md` and `dataviz_mcp/README.md`; tests in
  `test_scale_transform.py`; server tool-registry test updated.

### Summary marks carry their own statistics as direct labels

Generalised the direct-label rule to distributional/summary marks - boxplots, violins, error bars,
range bands - where a single mark's position *is* a set of computed statistics.

- **Direct-label principle extended** (`chart-annotations`, both copies + `docs/skills`). A box's
  hinges/median/whiskers (or a mean and its interval) are direct labels of that mark, under the
  same editorial restraint: label the few that carry the reading, retire the value axis they
  duplicate, leave the rest in the geometry.
- **R vehicle added** (`ggplot2-repair-patterns.md`, both copies). New "Direct-labelled
  distributions" pattern using `stat_summary(geom = "text", aes(label = after_stat(y)))` so the
  label is computed off the same stat that positioned the mark - never a hand-typed number.

### Selector/execution: redundant value axes, facet-by-series legends, and trend-table mismatch

Three canonical-example failures traced to `dataviz-selector` stating the right principles but
not emitting the enforceable contracts the build and execution gate need, plus two gate-scope
gaps.

- **Direct-labelled forms must emit the direct-label contract** (`dataviz-selector`, both copies).
  When the form is direct-labelled (lines, slopes, points carrying their own values), the plan
  names the labelled key set and declares that the value axis carries no reading, so the build
  drops its ticks, gridlines, axis line, and axis title (zero baseline only if a mark needs it).
- **Faceting by series makes colour a non-channel** (`dataviz-selector`, both copies). One titled
  series per panel: no legend or per-series colour key (pure round-trip against panel titles);
  one ink or focal-plus-grey. Drop a redundant 100%-composition mini-panel beside per-series
  share panels.
- **Shared-unit columns are commensurable** (`dataviz-selector`, both copies). Don't cite
  non-commensurability to justify a table when columns share a unit; route trend/shape headlines
  that also want exact values to a sparkline table-chart hybrid.
- **Execution gate scope widened** (`dataviz-execution`, both copies). `REDUNDANT_VALUE_AXIS` now
  covers the axis line and axis title, not just ticks/gridlines; `EXTERNAL_LEGEND`/
  `REDUNDANT_COLOUR` require revision (not a note) when panels are faceted by series.

### Layout: heterogeneous panel groups so an overview is not flattened into the detail grid

`select` can set an aggregate/overview panel apart from a small-multiple detail grid (the
aggregate-and-parts guardrail: a total panel, a composition panel, and a grid of category
panels). But `recommend_layout` only took a scalar `n_panels`, so twelve heterogeneous panels
became one uniform 4x3 grid, and the build handoff told the renderer to apply that grid
directly - discarding the overview/detail distinction and producing equally-weighted,
compressed panels.

- **`recommend_layout` gains an optional `panel_groups`** (`dataviz_mcp/layout.py`,
  `dataviz_mcp/server.py`). Each group `{role, n_panels, emphasis?, filled_marks?, x_slots?,
  y_slots?}` is sized as its own facet sub-grid and stacked as a full-width band; `emphasis`
  (>1) makes a band taller so an overview panel reads apart, not as one more equal cell. The
  per-band structure is returned as `regions` (`{role, facet_ncol, facet_nrow, n_panels, x, y,
  width, height}`) for the renderer to place. `role` is a free-text label echoed back, never
  branched on. Without `panel_groups` the single-grid behaviour is unchanged and `regions` is
  `null`.
- **The `dataviz-construct` build step now routes a declared overview/detail hierarchy through
  `panel_groups` and lays out `regions` as-is** (both skill copies, `docs/`), instead of
  flattening it into one `n_panels` grid.

### Layout: floor every facet panel to the profile height, not just continuous ones

A two-panel chart with long y labels and a wide left label band came out as a wide, short
strip (1,318 x 390-427): the panel width was starved by the labels and the canvas height was
derived from that starved width, dropping the delivery profile's own height entirely.

- **`recommend_layout` now floors each panel's plot height to the profile's per-row plotting
  height regardless of the y axis** (`dataviz_mcp/layout.py`). The first pass gated the floor
  on a continuous y axis (`y_slots == 0`), so a sparse discrete panel (`y_slots = 5`) still
  collapsed. The floor now covers both; row demand still wins once there are enough rows, so a
  tall ranked strip keeps scaling with its row count. The profile's `height_px` is loaded and
  used instead of being dropped.

### Execution gate: numbered correction checklist, echoed back by build

Audits of the review->build handoff showed the builder implementing only some of the
reviewer's fixes: a reviewer listing five corrections got two or three applied, the rest
silently dropped. `proposed_fixes` was an unordered prose blob, so a skipped item left no
trace.

- **`proposed_fixes` is now a numbered list and `changes_made` must echo it item-for-item**
  (`dataviz-execution` `claude`, `codex`, `docs/skills/dataviz-execution.md`, and the
  `stage_contracts.py` execution comment). Build addresses every numbered item in order and
  restates the same numbered list saying what it changed or `couldn't: <reason>`. The echo
  forces completeness - a dropped fix surfaces as a gap or an explicit "couldn't" instead of
  vanishing. No new stage, no schema change, no re-measure loop.

### Frame: the renderer owns the chrome, so the reserved bands are not a margin

A two-panel chart with long y labels collapsed to a wide, short strip. The builder had read
`reserve_frame`'s `reserved_px` (which looks exactly like a `margin()` call) and set it as
ggplot's `plot.margin`, while ggplot *also* laid out the title, axis and legend itself - so
the chrome was reserved twice (an empty band plus the renderer's own text) and the data panel
was squeezed toward zero.

- **`reserve_frame` now returns `plot_margin_px` - the outer edge alone - and its `plot_area`
  / `reserved_px` are documented as advisory** (`dataviz_mcp/frame.py`, `server.py`). The
  renderer lays out title/subtitle/axis/legend/caption natively inside the `recommend_layout`-
  sized canvas; the builder sets `plot.margin` to `plot_margin_px` and never derives margins
  from the bands. `plot_area` stays the blind clip check and the `place_on_marks` boundary;
  `frame_blocks` stay obstacles. Build contract, `karthik-data-visualization` and
  `dataviz-construct` skills, and docs updated to match. The margin is decoupled from the band
  sizes by construction, so growing the frame text can no longer grow the margin.

### Extract: printed axis labels survive per-observation date uncertainty

A production repair read a time axis labelled by year (2017-2026 visible), but because it
was unsure of each bar's exact month, it discarded the readable year ticks and substituted
synthetic sequential ids (P01-P118). That erasure propagated into the extracted table, the
chart plan, and a reused cached diagnosis - the rebuilt chart lost its calendar anchoring.

- **`dataviz-extract` now separates printed axis anchors from inferred per-observation
  position** (`claude`, `codex`, `docs/skills/dataviz-extract.md`). Legible tick labels,
  their positions, and the axis's stated meaning are directly-read source data and are
  preserved exactly; uncertainty about where an observation sits *inside* a labelled interval
  is recorded on its own and never licenses dropping the coarser labels the axis prints.
  Synthetic sequential ids stand in only when the axis prints no labels at all. Mirrors the
  existing "a missing label is not a missing category" guard, now extended to axis labels.

### Execution gate: one review, one correction, one verification (fold composition in)

The post-render execution gate ran two revision loops back to back - defects first, then
composition ("once the defects are clean") - so composition findings arrived after the
correction budget was already spent, and a composition fix (move the claim onto the focal
mark, demote a series to grey) could reopen a geometry defect a further loop then had to
catch. That ping-pong was the gate's biggest token/time cost.

- **Composition is now found in the same single review as the defects** (`dataviz-execution`,
  `dataviz-aesthetic`, `dataviz-construct`, `_CONSTRUCT_EXECUTION`). `dataviz-aesthetic` is
  still carried into the execution call, but the review looks at the export both ways - element
  by element for rendering defects and stepped back for composition - and names every
  consequential rendering defect *and* composition problem together, then consolidates both
  into one correction. Each still judges only its own territory; neither re-checks the other's.
- **The handoff splits the review from the correction and its verification**
  (`EXECUTION_SCHEMA`). `changes_made` alone conflated "what I found" with "what I did"; the
  schema now carries `findings` (the one consolidated review - each defect/composition problem
  with its `area` and `severity`), `proposed_fixes` (the correction before it is applied),
  `preservation_constraints` (what the revision must not disturb), `verification_criteria`
  (each fix plus a regression check on the touched regions), and `changes_made` (what the
  verification pass confirmed held).
- **Verification is a distinct step, not another review.** Refit first (deterministic) → one
  review → one consolidated correction → verify (fixes landed, regressions checked,
  baseline-or-revision chosen) → stop. How many correction/verify passes run stays the
  driver's budget.

### Canonical-run fixes: front-load label economy, guard heatmap scale, un-letterbox paired panels

Five defects from the latest canonical run, traced to producer-application gaps (the gate
knew the rule; the weak build model didn't act on it first-pass) and two genuine gaps:

- **Front-load editorial labelling + redundant-axis removal + panel-background contrast
  (`_CONSTRUCT_BUILD`).** A new first-pass step 4 in the placement mandate: label only the
  editorial set (identity, endpoints, focal, exceptions, exact lookups), never a value on
  every point; when the reading-carrying marks are directly labelled, drop that value axis's
  ticks/gridlines in the *first* render (declaring `inspection_contract.direct_labels`), not
  as a later revision; and colour every series to clear the actual plot-*panel* background, so
  a thin line/point needs real luminance separation (a pale yellow/green on a light panel is
  not an eligible line unless it is the focal-plus-grey highlight). Fixes the small-multiples
  case that labelled every point *and* kept the axis, and the pale-line-on-cream case.
- **Heatmap scale must resolve the reading (`dataviz-selector`).** A single sequential ramp
  only separates values within reach of one another; when one cell/row/column dwarfs the rest
  (a runaway "Other", one huge period) it saturates on the outlier and flattens everyone else
  into one shade. New guard: before choosing a heatmap, check the spread the colour must span;
  pull the dominant out, map a within-strip share/rank, use a quantile/log scale only when the
  skew is the honest story, or move the quantity to length/position. General principle, not an
  enumerated case.
- **Don't split a two-state comparison across shared-axis panels (`dataviz-selector`).** Two
  side-by-side panels sharing one category axis put each category's pair in separate frames -
  the reader matches position across a gap and two half-panels waste the frame on chrome. One
  frame (dumbbell, slope, diverging bars) is the default; separate panels only for genuinely
  non-commensurable states, not two shares.
- **Paired/few-row filled panels no longer letterbox (`layout.py`).** `recommend_layout` set a
  horizontal-bar panel's height from row demand alone, so a few-row panel on a wide canvas got
  a squat strip that flattened marks and crowded category labels (the token-vs-dollar share
  failure). Height now grows so a panel is no wider than `MAX_PANEL_ASPECT` (2.0); row demand
  already exceeds this once there are enough rows, so a tall ranked strip is unaffected. Two
  new tests in `test_layout.py`.
- **In-cell magnitude bars trail the number (`karthik-table-style`).** The number is the
  primary read (decimal-aligned, left, where the eye lands); the bar sits to its right as the
  secondary cue, not leading in from the left before the figure it encodes.

### Idea gate converges: one exhaustive pass, reconciled re-review, usable fixes, bounded revision

Downstream harness runs were looping at the planning stage - the idea gate would fix
the issues it named on round one, then raise a fresh "major" (an undefined claim term)
that was equally visible the first time, and the revision budget expired mid-loop. The
skill reasoning, not any schema, drove this. Four rules added:

- **One pass, exhaustive (`dataviz-idea-critique`).** Run all four questions to
  completion every pass and surface every fatal/major issue you can already see in one
  verdict; a defect visible on the plan is raised now, not saved for a later round.
- **Reconcile on re-review (`dataviz-idea-critique`).** When a prior critique of the
  same plan is supplied, classify each earlier issue fixed / still-open / regression
  instead of restarting cold; only genuinely new problems are raised fresh.
- **Usable fixes (`dataviz-idea-critique`).** Every fix must be directly applicable by
  the stage it routes to and respect the constraints that stage declares (a headline
  within its character cap); if a compliant literal will not fit, describe the change
  rather than hand over an over-budget string to reinterpret.
- **One authoritative claim, bounded revision (`dataviz-construct`).** The headline
  claim lives only in the insight artifact (later stages reference, never recopy a
  diverging version); a `revise` call gives the routed stage its own prior handoff so
  it corrects only what the critique names and preserves the rest, and gives the gate
  its prior critique on re-review.

`docs/skills/` mirrors for both skills brought current.

### Per-role frame measurement and a shared table constructor (harness findings #2, #3)

- **Measure each frame role at its own font and weight (#2).** The table planner
  measured title, subtitle and notes bundled with the headers at header size, bold
  (`table_layout.py`), so a real title - larger, not bold - was under-reserved and
  clipped. The planner now measures each block at its own size/weight (defaults:
  title 1.5x header and bold, subtitle at header, notes at body; all overridable via
  `typography`), reserves its band at that role's line height, and returns
  `frame_bands` (per-role text, `font_pt`, `bold`, `height_px`, `width_px`). The
  bundled-header measurement and the misleading scalar `block_font_pt` are gone;
  `reserved_band_px` is now the correct per-role sum.
- **Shared table constructor (#3).** New `dataviz_mcp/r/table_from_plan.R` +
  `dataviz_mcp/table_builder.py` build a gtable straight from a
  `recommend_table_layout` plan - applying the measured column widths, row heights,
  header band and the per-role frame bands verbatim - so a build model consumes the
  reservation instead of re-normalising row positions and re-guessing the frame (the
  hand-rolled failure that clipped a footer). It stays a recognised tableGrob, so the
  geometry inspector still tracks every cell. Exposed as the `render_table_from_plan`
  MCP tool; `karthik-table-style` (both variants) and the `_CONSTRUCT_BUILD` table
  path now direct builds through it, with the by-hand degrade path retained for
  harnesses without the tool.
- Harness findings #1 (recompute-on-change) and #4 (font-file resolution parity) not
  taken this pass; #5 (installed-skill sync) was already resolved locally.

### Fix two inspector false verdicts surfaced by the weak-model runs

- **Blank render reported a clean pass.** A near-empty export
  (`occupied_utilization_ratio` at ~0, the refit blank-PNG on a `patchwork` build)
  only produced a low, non-blocking `UNDERFILLED_CANVAS`, so
  `passes_geometry_checks` came back `true` on a blank canvas. A ratio at or below
  `BLANK_RENDER_MAX` (0.02) now raises a high, blocking `BLANK_RENDER` for both
  charts and tables - a blank export can never pass. Sparse-but-real layouts
  (above the floor) still take the soft chart-only underfill path unchanged.
- **Unrecognised table gtable manufactured false geometry defects.** A table that
  is not a `tableGrob`/`gt::as_gtable` gtable carries no per-cell bounds; its
  element bboxes leak the enclosing wrapper's extent, which raised spurious
  `OUT_OF_BOUNDS`. The out-of-bounds/containment check is now gated on
  `table_cell_bounds` being present, and the run degrades honestly to `incomplete`
  with a limitation noting the render should be inspected visually. Bbox-independent
  checks (undersized text, contrast) are unaffected, and a proper `tableGrob`/`gt`
  table still flags a real out-of-bounds cell.
- Both are in `dataviz_mcp/inspection.py`; covered by
  `dataviz_mcp/tests/test_inspection_gating.py`.

### Front-load the first-pass placement mandate for weak build models

- The construct pipeline now runs with minimal revisions, which exposed that
  first-pass placement was not reliable: the seven canonical cases in
  `case-comparisons.pdf` shipped clipped titles/footers and header bands
  overlapping rows. Root cause was *not* a missing instruction - the build stage
  already receives the placement mandate through the `_CONSTRUCT_BUILD` string in
  `stage_contracts.py`. But that mandate sat ~55 lines deep in a single run-on
  paragraph, and the builder *skills* (which are what the plain `dataviz-fix`
  skill path loads, since the build stage loads only the builder skill) did not
  state it at all. Weak build models read past it.

- Both delivery carriers now front-load the mandate as a short, numbered,
  tool-named "reserve before you render" block:
  - `karthik-data-visualization` (chart): recommend_layout -> reserve_frame ->
    place_on_marks, ahead of the render step, plus a label-vs-mark contrast
    default (a value on a dark/saturated segment takes its colour from the mark,
    not the canvas).
  - `karthik-table-style` (table): recommend_table_layout as the mandatory
    first-pass sizing path, the title/subtitle/footer reserved like the columns,
    the header band as its own layer, and a block wider than the canvas treated
    as `cannot_fit` (narrow/wrap/split), never clipped.
  - `_CONSTRUCT_BUILD` (harness/benchmark path): the same numbered block prepended
    ahead of the existing detailed prose.

- Validated empirically before landing: sonnet and haiku subagents ran
  `dataviz-fix` on two crime-scene sources (the clipped benchmark table and the
  dense ~11-series usage chart). Both sonnet runs and the haiku chart produced
  clean first-pass placement (tools invoked, direct labels, nothing clipped); the
  haiku table fixed the header overlap but still clipped the footer because it took
  the by-hand degrade path and skipped `recommend_table_layout`. Every result was
  strictly better than the pre-change crime scene. The residual weak spot - a weak
  model skipping the table-layout tool - is a harness-enforcement point (make that
  call non-optional in-pipeline), not a skill-wording one.

- No behavioural code changes to `dataviz_mcp/` tools; only the `_CONSTRUCT_BUILD`
  instruction string was reordered.

### Re-align `dataviz-eval` with its sibling gates

- `dataviz-eval` had drifted into a maximalist compliance machine: it demanded an
  explicit finding for dozens of sub-checks, said `Send` required *every* gate,
  release check, presentation check, semantic check, and carried action to
  `Pass` (only `Pass` closes), and re-ran the render-defect and composition
  checks that `dataviz-execution` and `dataviz-aesthetic` already own. The result
  was false positives (defects manufactured to fill the checklist) and `Redesign`
  fired on fixable execution nits or imagined ones.

- Eval now sits **above** the construct gates and **defers** to them: when
  execution and aesthetic verdicts are supplied it consumes them as the render
  evidence instead of re-deriving geometry, colour, precision, and composition.
  With no gate output it looks only for a render failure that *blocks the
  reading* - not a full re-audit. The five duplicated "release checks" are gone.

- Verdict discipline added: prefer the lightest verdict the evidence supports; a
  clean chart gets `Send` and the loop stops; `Redesign` is reserved for the
  *idea* (wrong question, form can't carry the claim, broken evidence-to-claim),
  and a fixable render defect is at most a `Revise`. "Clean, nothing to flag" is
  a valid result; `Unknown` and unavailable-evidence are footnotes, never
  blockers, and are never turned into `Fail`.

- SKILL trimmed ~250→~150 lines; framework reference and `docs/skills/` aligned.
  Only `dataviz-eval` changed - no other skill was touched.

### Part-to-whole check: keep the category-error test, drop the arithmetic one

- Both the generator (`karthik-evidence-builder`) and the verifier
  (`dataviz-idea-critique`) now apply only the **structural** part-to-whole check
  on both paths: a negative "share", or a net / delta / difference dressed as a
  share of a total, is a category error and fails. The **arithmetic
  sum-to-total** check is dropped entirely - correctly derived shares sum by
  construction, and parts read off a source image are approximate, so the test
  only produced rounding-noise false-fires.

- Completeness (a missing slice, overlapping categories, a subset shown as
  exhaustive) now rides on the existing universe/denominator check rather than a
  separate arithmetic reconciliation. Kills the part-to-whole revision loop on
  both the creation and repair paths.

### Measured table planning and nested text inspection

- Header planning requires complete text, including units/descriptions. Character
  counts cannot silently become blank headers with a fit verdict. Optional
  `max_header_lines` and column-width ceilings are enforced before compacting;
  the builder uses the returned wrapping and header-band height verbatim.

- Compact, type-relative cell padding is the default. The renderer adds no hidden
  outer margin, and the table skill prioritises information over decorative space.

- Construction now balances header/body wrapping against shared row heights to
  reduce internal whitespace before building. Long headers or isolated long cells
  no longer force natural-width columns; type, padding and graphic space remain
  intact. Width caps are optional, and headers can use inline-graphic columns' full width.

- Added `recommend_table_layout`: formatted content or a local JSON file, grid/ragg
  text metrics, wrapping, type floors, display-width constraints, and continuation
  pages with repeated identifiers. An explicit fallback identifies non-R metrics.
- Table skills choose emphasis, bars/dots, shading or sparklines from the reading
  task and scale semantics. Build applies measured geometry; execution inspects
  every page instead of using chart slot sizing/refitting.
- Table inspection captures nested text and inherited typography, flags cell
  overflow, checks displayed font size, and reports unsupported coverage honestly.


### The redundant-value-axis check no longer needs every mark labelled

A chart directly labelling most of its values still shipped a numeric y-axis, ticks, and gridlines. Root cause was in the detection, not the skill wording: `REDUNDANT_VALUE_AXIS` had two paths and both demanded completeness. The contract path fires on the editorial key set - but only when the builder *declares* `inspection_contract.direct_labels`, which the pipeline usually didn't. The geometry fallback (no contract) required a value label on *every* mark of *every* panel, so a chart labelling a lot but not all of its marks tripped neither path and kept its axis. Two changes close the gap.

- **Geometry fallback relaxed from every-mark to near-complete coverage.** `inspect_rendered_chart` now flags once every mark-bearing panel labels a share of its marks at or above a coverage threshold (`_REDUNDANT_AXIS_MIN_COVERAGE = 0.8`), not once every mark is labelled. Expressed as a ratio, it scales with panel size on its own: a 3-mark panel still needs all three, a 10-mark panel tolerates a couple unlabelled - and a focal-plus-grey chart labelling one bar of five (0.2) stays silent, because the axis still carries the reading for the unlabelled marks. Contract path unchanged and still primary; the geometry share is the conservative no-contract floor, which cannot tell a key mark from a filler one. `dataviz_mcp/inspection.py`; regression fixtures + tests (`bars_mostly_labelled` fires at 0.8, `bars_few_labelled` stays silent at 0.2) in `dataviz_mcp/tests/`; `docs/mcp.md`.
- **Skills now tell the builder to declare the contract.** `dataviz-execution` (both copies): the `REDUNDANT_VALUE_AXIS` entry gains an explicit instruction to pass `inspection_contract.direct_labels` (the labelled set, with `axes_id`/`role`/`expected_count`) at render time, so the flag fires on the editorial key set - endpoints and exceptions included - rather than waiting for the geometry share. `karthik-data-visualization` (both copies): the "one identification route per series" rule now points at the contract declaration so the key-set reading is available downstream.
- **Follow-up: geometry floor lowered from an 80% share to two labelled marks per panel.** The share was still too conservative. On a linear axis two labelled marks fix the pixel->value mapping, so the reader can recover every other mark and the ticks are duplicate ink. The floor is now an absolute count (`_REDUNDANT_AXIS_MIN_LABELS = 2`), not a ratio: a panel qualifies once at least two of its marks carry a value (or all of them, for a one- or two-mark panel). A single labelled mark still keeps the axis (one label cannot fix the scale). `dataviz_mcp/inspection.py`; fixtures/tests (`bars_two_labelled` fires, `bars_few_labelled` stays silent) in `dataviz_mcp/tests/`; wording synced in `dataviz-execution` (both) and `docs/mcp.md`.

### Stop a data label clashing with its own mark, and stop flinging displaced labels far

Two defects surfaced once inspection ran on delta-patched builds instead of full-source regenerations. Both are small, and neither needs a skill rule guarding it.

- **A value on its own mark is no longer a self-collision.** The inspector already exempts role `data_label` from the text-mark collision check; the false positives came from on-mark values arriving as role `label`, which is flagged (a `label` overlapping a mark it does not name is a real accidental overlap). The inspector now also counts `data_label` (not only `label`) as a mark's direct value label, so direct-label coverage and the redundant-value-axis check still fire either way (`dataviz_mcp/inspection.py`). Each renderer supplies the role its own way: on matplotlib the builder tags an on-mark value with gid `data_label:<id>` (documented in `dataviz_mcp/README.md`); on ggplot there is no gid to set, but an in-panel `geom_text`/`geom_label` is data-driven by construction, so the adapter tags it `data_label` outright (`dataviz_mcp/rendering.py`) - no geometric guessing, and the collision check keeps its meaning on matplotlib where intent is declared.
- **Displaced labels move the least distance that clears.** `_search_clear` (`dataviz_mcp/text_fit.py`) stepped outward in whole line-height rings and returned the first clear spot in a fixed compass order (up first) - so a label a few pixels would clear jumped a full line-height, often in the wrong direction. It now steps in quarter-line increments and, at the first clearing ring, returns the candidate nearest the anchor. Reach is unchanged.
- **No new skill rule.** Once on-mark values are `data_label`, the inspector exempts them and `place_on_marks` never de-collides them, so there is no false defect and nothing reverse-engineers grob positions into data predicates - the guard would protect a problem that no longer exists.

### Stop the reflexive 0-100 axis on a percentage - undo the prose nudge, trust the renderer's fit

A recent run drew a percentage line chart (values 1-44%) on a 0-100 axis - the top half of the plot dead. The renderers' own defaults (ggplot's Wilkinson breaks, Matplotlib's) already fit a value axis to the data range and never draw to 100 here; the 0-100 came from the build model *overriding* that good default, stamping a percentage's natural domain onto the axis. The build/tester prose had, with the layout-MCP coordinate-separation work, started saying "data scales represent the intended data domain" - which for a percentage reads as 0-100. That was the push.

The same visual bug had also been "fixed" once before (`9636814`, docs-only) and recurred, so the temptation was to over-engineer a `recommend_axis_range` planning tool. That was the wrong call: the renderer already computes a fitted range with nice breaks for free, so a tool would only re-implement that in Python *and* re-invite the explicit-`limits` override that caused the bug. The fix is to remove the push and let the default stand.

- **Undid the nudge.** "data scales represent the intended data domain" → "data scales span the data's plotted extent (not the measure's natural domain - a percentage is not 0-100 unless the data reaches it)", in the build contract (`dataviz_mcp/stage_contracts.py`) and the tester harness prose (`tester/local_runner.py`).
- **Build guidance (all copies).** `karthik-data-visualization` and the construct build stage now say plainly: let the renderer's own fitted range and nice breaks stand; override with an explicit range only for a deliberate zero baseline or a genuine full-range case, never to stamp the unit's ceiling on the axis.
- **No new tool, no schema, no routing flag** - deliberately. The renderer's default fit is the mechanism; the model's only job is to not override it without a reason.

### Conciseness pass across all 23 skills

The skill bodies had accreted through many iterations and picked up two kinds of bloat: the same rule restated three or four times within one skill (e.g. `karthik-data-visualization` stated "light background" and the direct-label scope rules in several sections at once), and cross-file rules re-derived in full where a summary plus a pointer to the owning skill would do (the small-multiples grid rules lived in full in both `dataviz-selector` and `karthik-data-visualization`; the focal-plus-grey colour rule in seven files). Several skills also carried single run-on bullets that buried the rule (one ~400-word bullet in `dataviz-selector`).

Every skill body was rewritten for concision without dropping a distinct rule: intra-file restatements collapsed to one canonical statement, run-on bullets exploded into scannable sub-points, and cross-file duplicated rule sets trimmed to a short craft summary plus a pointer to the owner skill (colour → `dataviz-color`, precision → `dataviz-precision`, small-multiples layout → `dataviz-selector`, composition → `dataviz-aesthetic`, annotation selection → `chart-annotations`). Owner skills keep the full rule.

- **No behaviour change.** Every MCP tool name, routing flag, schema reference, named gate, and directive is preserved; a token-level diff against the previous version confirms no identifier was dropped. Only wording and duplication were cut.
- **~18% smaller overall** (39.5k → 32.1k words across the Claude bodies), concentrated where the bloat was: `karthik-data-visualization` -42%, `dataviz-selector` -37%, `dataviz-orchestrator` -23%, `dataviz-fix` -22%, `dataviz-critique` -20%. The evaluation protocol `dataviz-eval` was cut conservatively (-18%) because its restatements partly serve as anti-rationalization guardrails, and already-lean skills (`dataviz-aesthetic`, `dataviz-idea-critique`, `karthik-powerpoint-style`, `dataset-question-generator`, `karthik-analysis-planner`, `karthik-data-cleaning`) were left largely untouched rather than forcing cuts that would lose specifics.
- Codex and Claude copies stay in sync (identical bodies; only the frontmatter `description` differs per surface, as before).

### Deterministic leaders, plot-boundary correction, and a classified correction cycle

Harness analysis of the repair loop found three places the model was still doing geometry by eye that the tools could settle exactly: it improvised a data-space `geom_segment` for a leader (which ran through a neighbouring label), it had no local fix for a label that crosses the *plot* boundary while sitting inside the canvas, and the inspector handed back an undifferentiated defect list that invited "apply every placement patch". All three are now mechanical.

- **`place_on_marks` returns native data coordinates for every movable label (`dataviz_mcp/text_fit.py`).** It inverts its own `data_to_pixel` affine (and each axis' `x_trans`/`y_trans` scale transform) to emit `placed_data` (where the label goes), `anchor_data` (the mark), and `leader_line_data` (`{from, to}` - the box-edge end and the mark end) when a leader is drawn. The builder draws the label and any connector from exact coordinates instead of guessing an `xend`/`yend` that misses the mark and cuts through whatever label lies between; the leader terminates at the bounding-box edge and the mark. A singular affine omits the data coordinates rather than fabricating them.
- **`plot_area` local correction on `place_on_marks` / `recommend_text_placement`.** A movable label left straddling the plot boundary is a clip canvas growth cannot fix (the box is inside the canvas, across the *plot* edge). Given the panel rectangle, the tool nudges it wholly inside and returns the exact `plot_boundary_correction` `{dx, dy}`, so the driver applies one specific move rather than re-placing everything. A label wholly inside, or a deliberate margin annotation wholly outside, is left alone; a corrected box that would collide is not silently shoved - it escalates.
- **`inspect_rendered_chart` classifies every defect and emits a `correction_plan` (`dataviz_mcp/inspection.py`).** Each defect carries a `defect_class` - `canvas` (grow it out), `placement` (an exact geometry-tool move), or `semantic` (a model judgement) - from a single code→class map keyed by every defect code, so a new code without a class fails a test instead of defaulting silently (the audit caught `TEXT_TEXT_COLLISION` and `HIERARCHY_TEXT_COLLISION`, previously unmapped). The report groups the defects into a `correction_plan` of those three classes; the `canvas` group carries the shared `growth_vector` (the same `suggested_dims`, null when nothing can grow), so "refit only when a growth vector exists" is a null check, not a judgement.
- **`dataviz-execution`, `dataviz-construct`, and `chart-annotations` (all copies) route on the classes.** The execution gate and the construct build/execution stages now read `correction_plan` and route by class - refit `canvas` (only on a non-null vector), apply the exact `placement` move through the geometry tools, escalate only `semantic` to a model patch - and draw leaders from `leader_line_data` / `placed_data` rather than improvising a segment. `chart-annotations` routes callouts through `plot_area` and the returned data coordinates too.

### Tool docs catch up to the 15-tool MCP surface

The `Tool contracts` catalog and the module map had lagged behind the tools added over the last several changes, so the two published references disagreed with each other and with the registered surface (the set asserted in `test_server.py`).

- **`dataviz_mcp/README.md`.** Its `Tool contracts` section documented only the six render/inspect/compare tools and never grew the nine advisors added since (colour/precision in `4d45f6b`; frame, `place_on_marks`, `recommend_text_placement`, `recommend_labels`, `recommend_layout` in later commits) - even though the root README names this file the home for tool parameters. Added concise contracts for all nine under two new subsections, `Forward geometry and text` and `Colour and precision advisors`.
- **`docs/mcp.md`.** The module map omitted `palette.py` (colour selection/scoring/sampling) and `precision.py` (spread-derived significant digits). Added both rows so the map covers every module behind the registered tools.

### `refit_chart`: close the render -> inspect -> resize loop in code

When a first render clips the canvas edge or squashes its facet panels, the fix is pure arithmetic - the inspector already reports the exact overflow in pixels and `suggest_dims_for_overflow` already turns it into a grown canvas - yet today it costs a full model turn: the fix vectors go to the model, which edits code and re-renders. `refit_chart` closes that loop deterministically.

- **`refit_chart` (new tool, `dataviz_mcp/refit.py`).** Renders, inspects, and while a resize-fixable defect remains (edge clipping, overflow, squashed panels) grows the canvas by the measured overflow and re-renders - up to `max_iterations`, honouring the delivery-profile ceiling (warned, never squashed) and stopping when a grow no longer reduces the residual (loop guard). It fixes only what growing fixes: underfill has no exact shrink vector, so it is reported (`underfilled` + a warning, a design call) but never resized, and label collisions stay `place_on_marks`' job. Canvas size, dpi, and the iteration cap are inputs with profile defaults, not baked constants. Returns the final artifact, inspection path, `final_dimensions`, a per-pass `history`, `warnings`, and a `resolved` flag. Proven live on both backends: a clipped matplotlib title (396px over the edge) clears to 0 in one grow; squashed ggplot facet panels grow monotonically until the loop's budget or the panel floor.
- **`dataviz-construct` (both copies) and the build/execution stage contracts.** The execution gate now runs `refit_chart` deterministically FIRST to settle resizable geometry, then escalates only the residual (label collisions, hierarchy, colour, precision, ink, underfill) to a model revision. The build stage no longer hand-edits canvas dimensions to chase clipping/overflow/squash - refit owns that.
- **`dataviz-execution` (both copies).** The published post-render gate now teaches the refit-first loop too: it had lagged behind the stage contract, still instructing the model to "apply the suggested dims and re-render" by hand. It now settles resizable geometry with `refit_chart` first and reserves the flag vocabulary (`suggested_dims`, `overflow_px`, `separation_needed_px`, panel heights) for the residual the resize loop cannot fix.

### First-build collision avoidance: reserve the frame blind, place on-mark labels from one measure render

Harness analysis of first-version charts found the revision loop is dominated by geometry the model was solving *by eye after* rendering: clipped/out-of-bounds text (73%), text-text collisions (67%), text-mark collisions (59%), underfilled canvas (34%). Two new deterministic MCP tools move that work before the first delivered chart, so the model closes the loop only on genuine residuals.

- **`reserve_frame` (new tool, `dataviz_mcp/frame.py`).** Places the chart's chrome - title, subtitle, caption, footer, axis and legend bands - blind, with no render, because chrome lives in the margins and does not depend on the data. Wraps each raw frame string to the canvas width, reserves a pixel band per block, and returns the `plot_area` rectangle the marks may fill plus placement-ready `frame_blocks`. Canvas size, dpi, and per-role font sizes are all inputs; a frame too big for the canvas is warned, never squashed. Kills clipped titles and half-empty canvases with no revision loop, and no extra render for frame-only charts.
- **`place_on_marks` (new tool, `dataviz_mcp/text_fit.py`).** Places labels glued to specific marks using their real pixel positions. After one measure render, the layout metadata's `data_to_pixel` transform and mark boxes let it project each label's `(data_x, data_y)` to its true spot, hand the marks in as obstacles, and de-collide through `recommend_text_placement`. Text-mark and text-text overlaps are resolved by geometry on the first delivered chart, not after a loop.
- **`dataviz-construct` (both copies) and the build stage contract.** The build stage now reserves the frame with `reserve_frame` before drawing and routes on-mark labels through `place_on_marks` after a single measure render, with `recommend_text_placement` demoted to the shared engine both front doors call.
- **`chart-annotations` (both copies).** The placement authority now routes to the forward tools too, and its by-eye rules stopped contradicting the separate-coordinates rule. Its Placement section had lagged: it taught only by-eye offsetting and told the author to make room by *extending the axis limits in the direction the text runs* - the exact scale-stretching `dataviz-construct`'s "keep coordinate systems separate" rule forbids. It now settles annotation geometry with `reserve_frame` + `place_on_marks`/`recommend_text_placement` where the harness has them (degrading to the same principles by eye where it does not), and reserves text room in the margin (or via `reserve_frame`), never by stretching the data scale - fixed in the placement bullets and the troubleshooting table.
- **`place_on_marks`: the no-transform error stopped lying about what ggplot emits.** The `ValueError` raised when no transform is supplied still listed `coord_flip`, non-identity scales, and faceted plots as cases the ggplot render "emits none" for - the exact cases the two commits below *added*. A driver hitting it would fall back to ggrepel for charts `place_on_marks` now handles. The message now names only the genuinely unsupported cases (non-Cartesian `coord_trans`/polar/sf, unreproducible date/logit/custom scales) and calls coord_flip / log-sqrt-reverse scales / facets supported, matching the adapter, `docs/mcp.md`, and `dataviz-construct`. Regression-guarded in `test_place_on_marks.py`.
- **`place_on_marks` now works on the ggplot2 path, not just matplotlib.** The ggplot adapter emits a `data_to_pixel` affine per panel, verified to land on a captured mark to the pixel. Coverage is any `CoordCartesian` plot: `coord_flip` (the affine carries cross terms - the flip maps x to the vertical axis, y to the horizontal), log/sqrt/reverse scales (each panel carries its `x_trans`/`y_trans`, which `place_on_marks` applies before the affine since the affine lives in scale-transformed space), and facets (one transform per panel, keyed to the panel's `axes_id`, so free scales resolve per panel). A non-Cartesian coord (polar/`coord_trans`/sf) or an unreproducible scale transform (date/logit/custom) emits none on purpose, and `place_on_marks` refuses without one (guarded) so a driver falls back to ggrepel rather than projecting through a wrong map. Also fixed: the transform was silently skipped when a builder returned `list(plot=, metadata=)` instead of a bare ggplot.
- **`fix`: ggplot rect marks are anchored by their real justification.** The adapter's rect reader assumed centre-anchoring, but ggplot's `GeomRect` draws at `(xmin, ymax)` with `just=c("left","top")`; the mismatch shoved each bar up by half its height (taller bars drifted higher, the tallest reported a negative top) and left by half its width, corrupting every mark box downstream geometry relies on. Now reads the grob's `just`/`hjust`/`vjust`. Regression-guarded with a vertical-column fixture (shared baseline, no negative tops, data-ordered heights, even spacing).

### Total + breakdown: the total is set apart from the grid, not a peer facet

- **`dataviz-selector` (both copies).** The licensed total-line-plus-breakdown pairing now specifies layout for the small-multiples case: the total view must be visually set apart (its own larger panel and labelled scale, a clear break), not dropped in as one more cell of the component grid. A total panel mixed among component panels at a different scale invites the same false-comparability read as heterogeneous units. (Case 03 embedded a 0-60T total as cell 1 of a per-model 0-6T grid.)

### Negative shares and convergent small-series clusters (canonical-examples audit)

Reviewing the canonical example set surfaced two more failures that shipped.

- **`dataviz-idea-critique` (both copies).** The DATA question now runs a part-to-whole check: when the form or a label calls the values shares of a total, the components must be non-negative and reconcile to that total. A negative "share" or parts that do not sum to the whole means the quantity was mis-derived (a net or delta relabelled as a share) - the plan fails until it is named correctly or the composition framing dropped. (A paired share chart shipped with negative percentages under a "each measure totals 100%" subtitle.)
- **`karthik-data-visualization` (both copies).** The shared-scale resolution rule gained a stop-point: labelling has a limit, and when several small series converge into a baseline cluster their labels collide as fast as the lines do. That is the signal to change the form (own panel/inset at a separating scale, or a table), never to stamp a value on every point of every line. (A seven-series line chart stamped every point and produced 60 measured label collisions.) This edit also restores a shared-scale bullet that the axis-range change below had inadvertently overwritten.

### Precision, label collisions, and over-long axes

A repair of an integer-percent line chart surfaced four rule failures at once - fabricated decimals, a 0-100 axis for data that maxes at 44, and endpoint value labels clashing with series-name labels that the "never moved" rule refused to separate.

- **`dataviz-precision` (both copies).** Added a hard source-precision ceiling: the spread rule can lower digits but never raise them above what the source carries, so integer inputs stay integers (no `44.0`, no `1.0`), and a column may not mix `36` beside `43.0`. Fixes fabricated and ragged decimals.
- **`dataviz-execution` (both copies).** Clarified the on-mark `data_label` "never moved" rule: it pins the label to its mark but does not make a collision *involving* it shippable. A data-label-vs-other-label overlap is still a geometry defect, resolved by moving the *other* (free/identity) label, flipping the data label's offset side, stacking, or cutting one - never by leaving the overlap. At a crowded line end the series name is the movable one.
- **`karthik-data-visualization` (both copies).** Added: fit the value axis to the data; a percentage does not earn a 0-100 domain. Upper bound sits just above the largest plotted value; zero baseline kept where the encoding needs it; full 0-100 only when that range is itself the point.

### Small multiples: one faceted grid, one unit - pulled out as a hard gate

A repair kept turning a mixed-unit comparison table (lines, $/line, chars, count, $/burst) into a five-panel small-multiples grid, and rationalised it in its own "Why" note as "panels preserve the distinct units." The rule already existed - but it was the last clause of a ~400-word bullet on layout, ordering, and scales, so the model never reached it, and nothing caught the violation before render.

- **`dataviz-selector` (both copies).** The same-unit requirement is extracted from the tail of the multi-series bullet into its own standalone bullet, worded as a hard gate: a small-multiples grid *asserts* its panels are commensurable, so different units per panel make it a lie however cleanly it tiles. The test is the unit of each panel's quantity, not the panel count or layout. Different units are named as an argument *against* one grid, not a property to "preserve"; the honest forms are a single table or separate individually-titled charts.
- **`dataviz-idea-critique` (both copies).** The EXPRESSION question now checks heterogeneous-unit facets by hand pre-render and routes them back to `select`, and calls out "the panels preserve the distinct units" as the tell-tale rationalisation rather than a justification.

### Layout: text triggers placement; data domains never reserve chrome

- **Placement is derived from content, not an optional plan flag.** Before the first render, build passes every reader-facing text block whose words and anchor are known to `recommend_text_placement` and applies its wrapping and placement. This closes the gap where a selected direct-labelling design could nevertheless mark placement planning "not required."
- **Labels use a judged readable measure, not a canvas fraction.** For every series/category, on-mark data, and axis label, build must pass `max_width_px` and `max_lines` based on the delivery condition, density, and available region. The existing 32%-of-canvas allowance now applies only to free annotations. Curtailment is opt-in (`allow_curtail: true`), retains `full_text`, and requires a compact key/footnote; otherwise an over-budget label stays intact and is reported for layout, wording, or form revision.
- **Data and layout coordinates stay separate.** Quantitative scales represent the intended data domain; labels, annotations, legends, titles, and their whitespace live in layout/screen coordinates. Builders may not expand a scale merely to reserve non-data whitespace or reserve the same space again in a physical margin. The rule is intentionally general—no chart type, label count, or example-specific schema was added.
- Updated the shared construct skill, stage contract, and local harness prompt; added contract and prompt regressions.

### Annotations: redefined as external facts, not filtered in-data callouts

The value-add gate never closed. Each failure - `Cereal reversal: 42% -> 37%`, `Meat doubles: 6% -> 12%` - produced another clause, and the model found another loophole around it ("it's a ratio, so it reframes"). Prose describing *worth* is infinitely gameable, and every clause overfit to the one chart in front of us. The two entries below (`aggregate/difference is a form`, `value-add gate`) are that dead end. Root cause was a category error: we treated a callout of an in-data quantity as a weak annotation to be filtered, when it is not an annotation at all.

- **The distinction, `chart-annotations` and `karthik-evidence-builder` (both copies each).** An annotation carries a fact that is *not in the dataset* - a rainy day behind a spike, a regulation, an acquisition, a change of government - which the chart's encoding structurally cannot draw. Anything already in the data ("peak", "all-time high", "X -> Y", a rank, a trend, a crossover) is a **direct label**, or it is nothing - never an annotation. The whole "mark the interesting data feature, then filter" apparatus (candidate inventory, concentration check, value-add gate, significance ladder, aggregate/difference clauses) is deleted, not extended.
- **The bar is self-enforcing.** An external fact cannot be obtained by studying the data harder - it comes from the brief, the domain, or the source, or it does not exist. So the default is no annotation and most charts stay unmarked, with nothing to rationalise: a fact is external or it is not. A cause invented to fill the slot is worse than a blank chart; a suspected link is worded as coincidence in time, never established cause.
- **A direct label is one mark's value, not a change - and only the few marks that carry the point.** Guards the other side of the swing: reclassifying in-data callouts as "labels" must not licence a wall of 200 stamped values, nor "X → Y" / "+38%" / "doubled" change-narration on marks. A change is the shape the chart already draws; its claim goes in the title, in words. A label carries a single point's value, on endpoints / the extreme / the mark the claim rests on. New mistake rows and label-section wording in `chart-annotations`; the evidence and `karthik-data-visualization` copies say the same.
- **Contract, `dataviz_mcp/stage_contracts.py`.** `candidate_annotations` items become `external_fact` + `anchor` + `source` (all required), replacing the self-justifying `why_it_clears_the_bar`. The idea-gate and `needs_annotations` prose realigned. `karthik-data-visualization` (both copies) reworded to send in-data findings to direct labels and reserve annotations for outside facts. Docs (`docs/skills/chart-annotations.md`, `docs/skills/karthik-evidence-builder.md`) rewritten. Contract suite 43 pass.

### Text placement: park labels beside their marks, by priority, not repel them

`recommend_text_placement` had one placement model for movable text: draw the box with its top-left *on* the anchor, and since the anchored point sits in `obstacles`, the box always overlapped its own mark and was always bounced away - via an 8-direction ring search up to 12 line-heights out - then given a leader line. So every direct label and value number landed somewhere far from its point with a dash back to it (the world-diet charts: series names on leader dashes, "≈40%" numbers scattered). There was also no hierarchy: category labels and free annotations competed first-come-first-served, so an annotation could take the spot a series label needed.

- **The anchor is the mark; the box parks beside it, `dataviz_mcp/text_fit.py`.** A movable `label`/`annotation` now parks one small gap beside its mark - preferred side first (`placement` = right/above/below/left, default right) - and carries no leader line when it lands adjacent. Only when no adjacent side at any of the label's marks is clear does it fall through to the old far search and grow a leader. Leaders become the rare fallback, not the default.
- **Category labels can slide along their series, `text_fit.py`.** A `label` may pass `anchors`, a list of candidate marks (e.g. several points along its line); it sits beside whichever is clear. Adjacency, not the endpoint, is what proves which series a label names, so a smothered endpoint no longer forces a dash.
- **Placement priority, `text_fit.py`.** Text is now placed least-free first - data labels, then category/series labels, then free annotations - so each tier becomes an obstacle the freer tier fits around; an annotation can no longer claim a series label's spot.
- Docstrings, `dataviz_mcp/server.py` tool contract, and `docs/mcp.md` updated; 4 new `text_fit` tests (adjacency-no-leader, blocked-side reparks without a leader, multi-anchor category label, tier ordering). Full suite 170 + 4 = 174 pass.

### Annotations: aggregate/difference is a form, not a licence

Yesterday's value-add rule stopped bare number-labelling but carved out aggregates and differences - and the pipeline began overproducing them. Charts filled with callouts like "A + B: 30% -> 35%", "+11 points" between two printed endpoints, and "Peak: 42%": each a sum or subtraction of two-or-three values already labelled on the chart, adding nothing and crowding the frame. Root cause: the gate's survivor clause ("a comparison the reader would have to compute") read as a whitelist for anything a calculation produced, so a one-step mental subtraction of two visible numbers counted as "computed" and survived.

- **Recovery test is effort, not whether a calculation exists, `karthik-evidence-builder` and `chart-annotations` (both copies each).** Aggregate and difference are forms, not exemptions: summing two labelled series or subtracting two labelled endpoints is arithmetic the reader does at a glance, so it drops like any other restatement. What survives is only what the reader genuinely cannot get by eye - a share or rank across many *unlabelled* marks, a ratio/multiple that reframes (not a one-step subtraction), a count over a long run - plus what is not on the chart at all (cause, consequence, threshold meaning, outside context, an easy-to-miss crossover/inflection). Each survivor must also carry the one headline claim; a true but incidental aggregate is cut.
- **Default to zero when title + labels already carry the claim.** Both stages now state the honest annotation count is often zero, and warn against manufacturing a computed callout to fill space. New common-mistakes rows in `chart-annotations`; the evidence stage words its candidate list as "correctly empty" when the claim and direct labels already deliver the point.
- **Step 4 gate wording, `chart-annotations`.** The value-add gate now also drops candidates that "recompute what labelled marks already show", closing the read that only literal label-restatements were rejected.

### Annotations: zero is the default, and the survivor list is a filter not a menu

The overproduction had a second cause beyond the aggregate carve-out: the pipeline was structured to *place* annotations rather than to *decide whether to*. `chart-annotations` Step 5 opened with "Maintain a clear primary focus" (presupposing a primary annotation exists) and framed a contrast pair as "spending the primary slot, leaving one supporting annotation" - a budget of ~3 to fill. And the new "what survives" list read as a menu to shop from, so the model would construct a ratio or rank just to have something to mark.

- **Start from zero, `chart-annotations` Step 5 (retitled "whether to annotate, then how many") and `karthik-evidence-builder` ("start from an empty list").** The default annotation count is none; a chart whose title states the claim and whose key marks are directly labelled is already finished, and most charts are. Add the first mark only when it clears the gate *and* the reader would genuinely miss or misread the claim without it; the "if you can't name what the reader loses when you delete it, it shouldn't be there" test. Never place a mark to look thorough, balance the composition, or use empty space. The evidence stage must not pad the candidate list or treat any count as a target.
- **The survivor list is a filter, not a menu (both skills).** Clearing a category ("technically a ratio", "a rank") does not by itself earn a mark; the quantity must be what the claim rests on and non-obvious. Constructing a ratio/rank mainly so the chart has something to point at is the signal to place none - guarding against the new whitelist becoming a nonsense generator.
- **`needs_annotations` defaults false, `dataviz_mcp/stage_contracts.py` and `tester/local_runner.py` selector prompt.** The routing flag is now set from whether the insight stage emitted any surviving candidate - default false when that list is empty - not from whether the form *could* host a callout. Removes the structural forcing function that pushed annotation work downstream on every chart. Contract change is prose-only; the 28 handoff/runner tests pass unchanged.

### Rendering/inspection guidance decoupled from this repo's own harness (not R-only)

Repairing a chart delivered as an HTML/SVG artifact exposed that the render/inspect guidance assumed this repo's own deterministic MCP tooling was always present. Outside that harness - the case for most users, and for any hand-authored HTML/SVG or JS chart the tooling does not cover - the skills forced a dead end: `dataviz-execution` said the geometry verdict "is not yours to eyeball" and made a visual read report geometry as permanently **unknown, never a pass**, and `karthik-data-visualization` called a hand-rolled SVG/JS renderer "never a rung on the ladder". Together those made the execution gate unusable and excluded the medium Claude artifacts actually use. The rendering itself stays the harness's job; the skill guidance now degrades gracefully.

- **A visual read is a real geometry check, `dataviz-execution` (both copies).** Reframed "Rendering and inspection": a deterministic inspector is the preferred path *when the harness provides one* (this repo still ships `render_and_inspect_chart` / `inspect_rendered_chart`), but when it is absent - the common case, and the case for HTML/SVG or any uncovered renderer - inspecting the exact export by eye at delivery size is a legitimate check that can support `deliver`, not a permanent unknown. Honesty preserved: what a picture cannot settle (sub-pixel overlap, exact point size) is a limitation, not a claimed measurement. Added a bridge that the named flag codes are what this repo's inspector emits, to be applied by eye where it is absent.
- **Renderer choice is free; the ugly default is what fails, `karthik-data-visualization` (both copies).** Rewrote the renderer ladder: prefer a deterministic backend for the geometry metadata *if the harness has one*, otherwise use whatever suits the medium - a hand-authored HTML/SVG chart, a plotting library, ggplot2, or Matplotlib. What fails the skill is the *default, unconsidered look* (dark canvas, monospace, raw library defaults), not the choice of renderer: a hand-authored HTML/SVG chart designed to the House visual defaults is a legitimate rung; a ggplot2/Matplotlib chart left at its theme default is not.
- **Geometry-tools framing made conditional, `dataviz-construct` (both copies).** The "canvas and text placement are resolved by tools" section now states the deterministic tools remove the guess where the harness provides them, and the same guesses are settled by rendering and inspecting by eye where it does not; the tool names are the mechanism, applied visually when the tools are absent.
- **Visual inspection is a supporting check, `dataviz-orchestrator` (both copies).** "Inspect visually and record uncovered geometry as unknown" became "inspect visually - a real check that can support delivery - recording only what a picture cannot settle as a limitation"; the ggplot2→Matplotlib example generalised to "a weaker renderer".

### Selector: do not invent groupings to manufacture a claim

A chart collapsed several distinct categories into one bucket to force a clean two-way crossover, discarding the categories that actually carried the shift. Naming the specific redundancy was not enough - the stronger, more general rule is about grouping itself.

- **New Hard guardrail, `dataviz-selector` (both copies).** Merging categories into coarser buckets changes what the data says, so grouping needs a reason in the data or the question - a meaningful taxonomy, a domain threshold, a grain the audience reads in - never that the coarser cut produces a cleaner pattern. The standard licensed exception is rolling an immaterial long tail into an "Other" bucket: it groups what the claim is *not* about. The test: suspect when it merges the very categories the claim rests on to sharpen that claim; fine when it sets aside residual categories the claim does not depend on.

### Selector: small multiples need shared units, and one message stays one graph

Two related failure modes the selector did not catch: a small-multiples grid whose panels carry different units (length beside currency beside a count), which reads as a valid side-by-side comparison but is not; and two graphs re-explaining what was one graph.

- **Small multiples require shared units, `dataviz-selector` (both copies).** Panels in a faceted grid must share one unit - the grid invites side-by-side comparison, and heterogeneous units make that comparison meaningless while the form implies it is valid. Different units → not small multiples: use a table or separate individually-labelled charts. Called out as distinct from the shared-vs-free scale choice, which only applies within a single unit.
- **One message, one graph, `dataviz-selector` (both copies).** Extended the existing "two panels, same grain and numbers" guardrail to the softer case of a second view re-stating a message the first already carries. The one licensed pairing is decomposing a non-100% stacked bar into a total trend line plus per-component small multiples (total and mix are two different messages); explicitly excludes the 100% stack, whose constant total is a flat, information-free line that does not earn its own graph.

### Selector: gate small multiples on crowding, and add a separate dense-series smoothing rule

The selector reached for small multiples too readily - faceting a handful of lines that a single direct-labelled panel would carry - and had no rule at all for overlaying or substituting a smoothed trend on a noisy series. The "many comparable series" bullet jumped straight to facet layout with no "when", and smoothing existed only as a narrow relationship-regression aside.

- **Small multiples now gated on crowding, in `dataviz-selector` (both copies).** Default is a single panel with direct-labelled lines; move to small multiples only when that panel fails - too many series to direct-label, or lines overplotting into spaghetti. Series count and overplotting are the trigger; lines crossing or a noisy shape do not by themselves justify faceting. The existing facet-layout guidance now hangs off "once faceting is warranted".
- **New standalone smoothing rule, `dataviz-selector` (both copies).** When a single series carries so many data points that connecting them all buries the trend, either overlay a smoothed trend (loess/regression) on the faint raw series or drop the connecting line and show points-as-scatter with the smoothed trend through them. Explicitly driven by point density within one series, unrelated to series count or the faceting decision. Cap ~1-2 smoothed lines per graph; show the smoother's uncertainty, keep real turning points, mark extrapolation as projection. General principle, no enumerated counts.
- **Ordering made load-bearing.** Small-multiple panels now order by decreasing peak value or decreasing story importance (top-left to bottom-right), and when the key story is not the largest panel, mark it with a heavier line weight rather than moving it out of magnitude order (`dataviz-selector` + `karthik-data-visualization`, both copies). Ranking bars: horizontal bars go longest-at-top and descending - never input/alphabetical order - while vertical bars are noted as less order-sensitive (`dataviz-selector`, both copies).

### New `dataviz-aesthetic` composition gate - makes charts read as premium, not styled-default

Charts cleared of every rendering defect still read as busy, generic, styled-ggplot output - nobody owned the "does it look composed" judgement. Execution owns element-level defects, eval owns send/meaning, critique owns alternatives; composition had no home.

- **New skill `dataviz-aesthetic`.** A post-render composition gate run as one holistic step - step back and read the whole export at delivery size as a picture - answering five questions: what is seen first, is anything competing with it, does every box/rule/colour/bold phrase earn its place, is whitespace grouping or merely filling, and does it look composed rather than styled-default. It routes composition fixes back to build and never re-plots. Sharp delineation from `dataviz-execution`: it assumes the defects are clean and never re-checks geometry, precision, or CVD. No fixed emphasis count or banned-furniture list - the principle is one held emphasis and no unearned ink. Both copies; `docs/skills/dataviz-aesthetic.md`; listed in root and docs READMEs.
- **Wired into the pipeline as the final execution step.** `dataviz-execution` now loads `dataviz-aesthetic` and runs the composition pass once defects are clean, before delivering; the construct `execution` stage bundles both skills (`dataviz_mcp/stage_contracts.py`) and its instructions name the pass.
- **Composition intent seeded at planning/build.** `karthik-data-visualization` now says to decide the single focal element before drawing (not as an end-of-run highlight) and to run the composition read at inspection; `dataviz-selector` notes that choosing the form is choosing what the reader sees first. Premium by construction, verified by the gate.

### Direct-label editorial scope is owned by the core skill; axis drops on the key labels, not all

Charts from the pipeline read busy and "not premium" - too many direct labels, and value axes kept even when the points that matter were already labelled. Two causes: nothing decided *what deserves a direct label* before `recommend_labels` filled its budget, and the redundant-axis principle was worded as if it needed *every* mark labelled.

- **`karthik-data-visualization` owns "what earns a direct label".** New rule: a direct label is not the default for every point; decide the editorial scope first - a series' identity, an endpoint, the focal comparison, a genuine exception, or an exact lookup - and leave the rest in the data. The label tools pick feasible points *within* that scope and place them; they never widen, add, or rewrite it. Over-labelling named as the common reason a chart looks cheap. General principle, no enumerated counts. Both copies.
- **Axis-drop rule relaxed to the key set.** The quantitative drop-unless test now reads: remove the value axis when the marks that carry the reading are labelled - you do not need every point labelled, only the ones the reader would otherwise read off the scale. `karthik-data-visualization` (both copies).
- **`dataviz-execution` aligned.** `REDUNDANT_VALUE_AXIS` prose now states the flag fires from the declared direct-label contract (the key set, so labelling only endpoints/exceptions trips it), with the every-mark geometry path described as the conservative floor used only when nothing is declared. Eraser-test bullet extended to labels themselves: a label repeating a labelled neighbour's level/shape is redundant ink. No code change - the contract path already behaved this way. Both copies.

### `recommend_text_placement` flags an annotation that restates the data label beside it

The value-add gate is a skill rule the build model must follow; nothing enforced it mechanically. The label-positioning tool already knows both the annotations and the on-mark `data_label`s and their positions, so it is the right place to catch the restatement subset.

- **`recommend_text_placement` returns `redundant_annotations`.** A free annotation whose single data value (years/coordinates ignored) a nearby `data_label` already prints - a "Peak: 42%" beside a mark already labelled 42% - is recommended for removal, with a warning on the block and an entry `{id, restated_value, data_label_id}`. A comparison naming two values ("from 51% to 26%") or a computed delta whose number is on no label ("up 9 points") carries its own numbers and is never flagged. `dataviz_mcp/text_fit.py`, `dataviz_mcp/server.py`; documented in `docs/mcp.md`; `chart-annotations` points the gate at it; regression tests in `dataviz_mcp/tests/test_text_fit.py`.

### Benign annotations get an operational value-add gate

A `dataviz-fix` chart carried callouts like "Up 9.0 points", "highest output: 340 lines", and "Peak: 42% in 2000" - each restating a value a direct label already printed or a rank the geometry already showed. The rule against this existed in `karthik-evidence-builder` ("a mark that restates the obvious, or that the axis already shows, is clutter") but was a single soft sentence, and `chart-annotations` - the ranking gate - had no restatement reject at all, so benign candidates were ranked and kept.

- **`karthik-evidence-builder` makes the value-add test operational.** An annotation adds value only when its content cannot be recovered from the marks the reader already sees - their direct labels, the axes, the title. Three benign patterns are named as general classes that never earn a mark alone (restating a labelled value; naming a rank the geometry already shows; restating a change two labelled endpoints already display), against what does earn one (a computed comparison, a cause/consequence, a threshold's meaning, outside context, attention to an easily-missed feature). `karthik-evidence-builder` (both copies); mirrored in `docs/skills/`.
- **`chart-annotations` adds the reject step to the ranking gate.** New "value-add gate" in Step 3 - drop every candidate whose content is recoverable from a label, axis, title, or obvious rank *before* ranking; rank only the survivors. Step 4 and the pitfalls table updated to match. General principle keyed on "recoverable from the marks", no enumerated chart. `chart-annotations` (both copies); mirrored in `docs/skills/`.

### Years read as labels, not measurements; and the redundant-axis flag fires in facets

A `dataviz-fix` run on a faceted shares-over-time chart printed the year axis as `1,970 2,000 2,030` (thousands separators on a year) and drew both a numeric value axis and a direct value label on every point in every panel - duplicate ink the inspector let through.

- **`dataviz-precision` gains a "labels are not measurements" rule.** A value that names a position on an axis - a year (`2000`, not `2,000`), a quarter, a month number, a rank, a stage, any sequence/ID used as a coordinate - is a label, not a quantity: no thousands separator, no spread rounding, no forced decimals. It is not the exact-lookup override (which preserves the digits of a *quantity*); a temporal or ordinal coordinate is simply outside the spread rule, including when quoted in an annotation ("in 2000"). `dataviz-precision` (both copies); mirrored in `docs/skills/dataviz-precision.md`.
- **`inspect_rendered_chart` now fires `REDUNDANT_VALUE_AXIS` in facet grids without a declared contract.** The check needed a caller-supplied `direct_labels` contract, so a facet grid that labelled every mark but declared nothing slipped through. It now also derives coverage from the mark geometry - grouping by axes, which marks and value labels carry reliably even where tick labels do not - and flags once every mark-bearing panel has a value label on each of its marks. Contract path unchanged; geometry path runs only when the contract found nothing, so no double-flag. `dataviz_mcp/inspection.py`; documented in `docs/mcp.md` and `dataviz-execution` (both copies); regression test + fixture in `dataviz_mcp/tests/`.

### The selector no longer stands a time axis on its head or lollipops a magnitude

A `dataviz-fix` run on Q1–Q4 metrics (a time series) produced small multiples with the quarters laid down the y-axis reading Q4-at-top to Q1-at-bottom - time climbing upward - and each value drawn as a dot on a hairline stem. Two mis-steps: the ranked-horizontal-bar layout got applied to an ordered/time axis (which is not a ranking to sort or flip), and a single-value magnitude was drawn as a lollipop instead of a bar.

- **`dataviz-selector` gains two general rules.** (1) An intrinsically ordered category axis - time, stages, sizes, ranked bins - keeps its sequence order and natural reading direction (left-to-right, or top-to-bottom when vertical), never sorted by magnitude or inverted so the sequence climbs bottom-to-top; magnitude-sorting and the horizontal-bar layout are for nominal categories only, and the rule holds per panel inside small multiples. (2) A single value per category read as magnitude is a bar - the filled length is the cue - and a lollipop/dot-with-stem is reserved for many dense categories where the endpoint matters more than the filled length. General principles keyed on "ordered axis" and "single-value magnitude", no enumerated dataset. `dataviz-selector` (both copies); mirrored in `docs/skills/dataviz-selector.md`.

### `recommend_text_placement` stops shoving on-mark labels off their marks

A stacked bar whose segment values (`44%`, `39%`, …) belong centred inside each segment was run through `recommend_text_placement` with the bars passed as `obstacles`. Every value was `role: "label"` = movable, so the tool did exactly what movable means: pushed all 16 off their bars, drew leader lines, and by retry clipped them off-canvas. The two free callouts on the same chart placed cleanly - proof it was the routing, not the geometry. A value the plotting layer already centred on its mark is position-fixed by the data, like a title, not a free annotation to de-collide.

- **New `data_label` role - on-mark labels are wrapped but never moved, and never de-collided against their own mark.** `data_label` joins title/subtitle/footer/caption as pinned (wrapped in place, no leader line), but wraps to the narrow annotation band, not the full canvas width, so a short segment value never wraps like a title. Its own bar must not be passed as an obstacle. Only free callouts (role annotation/label) still get obstacle de-collision. General principle - any plotting-layer-centred label (stacked-bar segment value, point label), no enumerated chart type. `dataviz_mcp/text_fit.py`, `dataviz_mcp/server.py`; documented in `docs/mcp.md` and `dataviz-execution` (both copies); regression test in `dataviz_mcp/tests/test_text_fit.py`.

### The inspector blocks series that have no identity route at all

A chart shipped with several colour-distinguished lines but no legend and no direct labels - the reader could not tell which line was which. The right fix was to label the lines. Nothing caught it: the inspector flagged a *redundant* legend (`EXTERNAL_LEGEND`, low) but had no check for the inverse, and its own comment declared "many crossing lines with no labels" a legitimate, silent case - which it is only when a legend keys the colour.

- **`inspect_rendered_chart` gains `UNIDENTIFIED_SERIES` (high, blocking).** Two or more series distinguished only by colour, with no legend, no direct labels, and no per-facet naming, now block. The trigger keys on colour (≥2 distinct series colours) so a single focal series, a focal-plus-grey design, and series told apart by a channel the inspector does not read stay silent. The message names direct labels as the preferred fix, a legend as the fallback. `dataviz_mcp/inspection.py`; documented in `docs/mcp.md` and `dataviz-execution` (both copies).

### The selector no longer reads "shares sum to 100%" as a vote for a stack

A `dataviz-fix` run on age-composition shares chose a 100% stacked bar even though the headline and every annotation were component trajectories (one group up, two down, one stable) - exactly the comparisons a stack hides, since only its outer edges have a stable baseline. The routing rule already existed; it never fired because the reasoning treated "the parts total 100%" as evidence for a composition form.

- **`dataviz-selector` now guards the data-property-to-form inversion.** The composition bullet states that a dataset being compositional (parts summing to a fixed total) is a property of the numbers, not a reason to choose a stack: decide the form from what the claim asks the reader to read, and route component-trajectory claims to lines/slopes/small multiples/grouped bars/tables even when the shares total 100%. General principle, no enumerated dataset or trigger. `dataviz-selector` (both copies); mirrored in `docs/skills/dataviz-selector.md`.

### Displaced labels get a leader line, and the selector drops dot plots

A fresh canonical-example run left two things a weak model kept reproducing: a moved data label that floats between neighbouring series (so `36%` and `24%` no longer pair with their points), and dot plots chosen for categorical-vs-numerical comparisons that read worse than bars or a slopegraph.

- **`recommend_text_placement` returns a `leader_line` for any label moved off its point.** De-collision already moves a colliding label to the nearest clear spot, but nothing told the builder to reconnect it. A movable block that ends up off its original anchor now returns `leader_line` (`{from,to}` in canvas px, box-perimeter to the anchor) plus a warning - ggrepel's segment - so a displaced label still pairs with its mark. `dataviz_mcp/text_fit.py`, `dataviz_mcp/server.py`; documented in `docs/mcp.md`.
- **`dataviz-selector` no longer endorses dot plots, and slopegraphs carry more than two periods.** Removed dot plots from the two-point, composition, and magnitude-channel guidance (dumbbells, paired bars, and scatter stay - a dot as a categorical-vs-numerical mark does not). Slopegraphs are now stated to carry several ordered positions as one labelled line per category, labelling both end columns and showing every value. The small-multiples bullet gained the missing shared-vs-free decision: free per-panel scales when each panel's shape or turning points are the message and magnitudes differ enough that a shared scale flattens the small series, a shared scale only when comparing levels across panels is the claim. `dataviz-selector` (both copies).

### `recommend_text_placement` can shrink a cramped label and recommend a portrait flip

Placement had two escalations when a movable block would not fit - move it, or tighten its wrap - and then gave up to hand-review. Two more, both build-phase (this tool runs after the words exist; nothing is asked of `recommend_layout`, whose dims other harnesses already own):

- **Shrink toward a legibility floor before tightening the wrap.** A movable block with no clear spot at full size now steps its font down (largest that fits) toward `min_font_pt` (default 8pt, the inspector's floor, never below) and re-searches for a clear spot, returning `suggested_font_pt`. A shrink can never manufacture an undersized-text defect. Fixed roles (title/subtitle/caption/footer) never shrink.
- **Recommend a portrait flip when landscape stays cramped.** When text is still unresolvable on a landscape canvas after moving and shrinking, the tool returns a canvas-level `suggested_orientation: "portrait"` and a swapped `suggested_canvas`. Advisory only - it cannot move the data marks, so a later build stage flips the canvas, re-renders, and re-runs placement against the new mark geometry. `dataviz_mcp/text_fit.py`, `dataviz_mcp/server.py`; documented in `dataviz-construct` (both copies) and `docs/mcp.md`.

### Two more eraser-test flags, and the layout tool stops recommending slanted ticks

A canonical-example run showed a weak model reproduce three style bans the tools never checked: rotated x-axis labels, an external legend, and colour that only restated the facet. Two were unenforced, one was actively mis-advised.

- **`recommend_layout` never recommends rotation.** The style bans slanted ticks, but the layout tool set `rotate_x_labels = True` whenever labels overflowed their slot - telling a weak model to do the banned thing. It now keeps `rotate_x_labels` at `False` and, on overflow, warns to keep labels horizontal and abbreviate, thin to every-Nth tick, or widen the slot - never rotate. `dataviz_mcp/layout.py`.
- **New `EXTERNAL_LEGEND` and `REDUNDANT_COLOUR` inspection checks (both low, non-blocking).** The eraser test made mechanical for the other two round-trips. Colour is duplicate ink when it only restates a grouping the plot already encodes another way - one series per facet, one fill per named bar, or series that already carry direct labels; a legend is a round-trip whenever the series are already named on the plot by direct labels (however many share the panel), facet titles, or category ticks. Both stay silent when colour or a legend genuinely carries what no other channel does: several series crossing one panel with no direct labels, or a focal-plus-grey highlight (fewer fills than bars). Line series now carry their `colour` in the render metadata so redundancy is judged by value. `dataviz_mcp/rendering.py`, `dataviz_mcp/inspection.py`; documented in `dataviz-execution` (both copies) and `docs/mcp.md`.

### Three canonical-example failures moved out of the model and into the tools

The canonical-example harness (five source charts run end to end) left three failure modes that a weak model kept reproducing because the judgment lived in prose, not in a deterministic check. Each is now a tool that computes the answer, with a one-line pointer from the skill - the same content-vs-mechanism split the geometry and precision tools already use.

- **New `recommend_labels` - selects which points to label, so "keep every value" stops meaning "print every value".** A request to keep every visible value is a request to *preserve* every value in the data (reconstructable, in a table or note), not to stamp a label on every point - which collides into a repeated-value pile-up (the seven-series small-multiples case). Given each series' ordered `values`, it claims endpoints and extremes first, then fills a per-series budget with the largest step-to-step changes, and returns the indices to ink with a reason each. It selects points, not placement; feed the anchors to `recommend_text_placement`. `chart-annotations` (both copies) points at it from Step 5. `dataviz_mcp/labels.py`.
- **`recommend_precision` will not let a nonzero value display as `0`.** When a value far smaller than the column spread would round away at the uniform place - a small unit cost beside large counts, a lone focal annotation (the mobile-lookup case showed `$0.019` as `$0.0`) - the tool refines the place just enough to keep the smallest nonzero value one significant digit, never coarser than the spread place and never finer than the source digits carry, and returns `zero_collapse_prevented: true`. A displayed `0` now always means the value is zero. `dataviz-precision` (both copies) documents the guard. `dataviz_mcp/precision.py`.
- **New `UNDERFILLED_CANVAS` inspection check - the opposite of squashed.** Keyed to the already-measured `occupied_utilization_ratio`: below threshold the canvas is mostly empty (the five sparse dot panels that should have been the requested table). A low suggestion on its own - a single big number is allowed to sit in space - it escalates to medium when text is also undersized, the empty-and-tiny layout whose fix is a denser view or the requested table. `dataviz-execution` (both copies) documents it. `dataviz_mcp/inspection.py`.

### Two forward geometry tools + fix vectors, so a weak model sizes and places before it clips

The staged pipeline caught clipped titles, squashed facets, and colliding annotations only *after* render, in `inspect_rendered_chart` - leaving a weak model to burn its revision budget guessing new dimensions. Geometry is mechanism, not build judgment; these move it out of the model, the same split colour and precision already got. No hard gates - the harness owns iteration.

- **New `recommend_layout` - sizes a clip-safe canvas before build.** Returns `width_px x height_px x dpi`, a facet grid, x-label rotation, and reserved title/subtitle/footer bands from the chart's *shape as counts*, not a chart-type table: `x_slots` / `y_slots` (discrete positions per axis, 0 = continuous), `filled_marks` (bar/tile vs point/line), `n_panels`, line counts. One rule - each axis needs `slots x per_slot_floor` px, a continuous axis takes a pleasant aspect, faceting multiplies via an aspect-fill grid, `y_slots` grows height (labels stack) while `x_slots` grows width toward a density floor and then triggers rotation (a property of horizontal text, not a regime). Demand past the delivery ceiling is *warned*, never squashed. No regime enum, no count thresholds. It sizes the box; it never picks the chart. `dataviz_mcp/layout.py`.
- **New `recommend_text_placement` - wraps and de-collides text on the fixed canvas.** After the title/subtitle/caption/annotations are written, it wraps each block to fit its room and moves any annotation that collides with another label, the canvas edge, **or a data mark** to the nearest clear spot (ring search); marks are passed as `obstacles`, so annotation-vs-data is de-collided every time, not just text-vs-text. Fixed roles are wrapped, never moved. Returns wrapped text, predicted bbox, and a moved `suggested_anchor` / tighter `suggested_wrap`. It fits the annotations already chosen; it invents none. `dataviz_mcp/text_fit.py`.
- **`recommend_layout` reads the ggplot `scales=` vocabulary tolerantly, not literally.** The model naturally emits `free_y` (or `free_x`), the geom's own words - but the tool only tested `facet_scales == "free"`, so `free_y` silently fell through to a fixed grid and lost the per-panel axis band it needed. Now `fixed / free / free_x / free_y` (plus `free_both`) are all understood: a free *y* axis reserves the band (`free`, `free_y`), a free *x* axis does not (`free_x`), and the canonical value is echoed back as `facet_scales` so the caller keeps the axis-specific choice for the renderer. A genuinely unrecognised value degrades to `fixed` *with a warning* - never a silent drop, and never a hard reject that would take colour and precision plans down with it. `dataviz_mcp/layout.py`.
- **`inspect_rendered_chart` now returns fix vectors, not just defects (schema v3).** Each clip carries per-edge `overflow_px` and `grow_margin_px`; each label collision carries `separation_needed_px`; new `panel_heights_px` / `min_panel_height_px` expose squash; and a `geometry_summary` block ranks the worst offenders and computes `suggested_dims` from the same `layout.py` math - so a revision reads "grow the top by 14px" instead of an eyeballed nudge. Forward and backward geometry now share one vocabulary.
- **`dataviz-construct` and `dataviz-execution` document the two resolution points and the fix vectors** (both `{claude,codex}` copies). Layout resolved at `select` and applied at `build`; text placement at `build` after the words exist; the inspector's `suggested_dims` applied at `execution`.
- **New `REDUNDANT_VALUE_AXIS` inspection check (backward, low severity).** The eraser test made mechanical: when a chart's direct-label coverage is complete (every mark carries its value) yet the numeric value axis still renders ticks, those ticks + gridlines are duplicate ink. Only numeric ticks flag - category ticks name the marks and stay. It is a suggestion, never a blocker (a zero baseline or scale reference can still earn the axis), surfaced in `redundant_value_axis` and acted on by `dataviz-execution`.

### Harden the construct tail for a weak-model harness

Follow-ups to the construct coalescing, aimed at running the pipeline on cheaper / open-weight models that cannot be trusted to hold large contexts or remember an artifact from two stages back. Each closes a route by which the machine contract relied on a smart agent's memory.

- **The insight artifact is threaded explicitly across the idea gate.** The `idea` stage emits a critique, not a plan, so `build` cannot read the stage before it for what to draw - it needs the `insight` artifact (headline claim, candidate annotations) that reached `select` two stages back. A mechanical harness feeding each stage only its predecessor's output would drop the headline claim at the gate and improvise the title at build again. New `Stage.also_reads`; `idea` and `build` both declare `also_reads=("insight",)`.
- **Precision is resolved once and only applied at build - `dataviz-precision` is no longer carried into the build call.** The one precision judgment (exact digits vs the spread rule) is already decided at `select` per display group, and the precision of numbers inside claim text is decided at `insight`. The format itself is a deterministic function of the values and that flag (`recommend_precision`), resolved by the driver between select and build. Build applies the resolved format and reproduces claim-text numbers verbatim - it decides nothing about precision - so the 773-word skill body stops riding in the fattest call. `needs_precision_plan` now triggers the resolve step, not a skill load. `karthik-table-style` applies the resolved per-column format; `karthik-evidence-builder` states each value to the precision the evidence supports.
- **Colour follows the same split - `dataviz-color` is no longer carried into the build call either.** The colour judgment (available source, focal series, semantic meaning) moves to `select` as a compact `colour_plan` field - not by loading the 1430-word colour skill into the critical select stage: the select adapter grew ~155 words and still loads only `dataviz-selector`. `colour_groups` and `colour_role` were already select's. `recommend_colours` resolves the plan into an ordered palette (checked by `validate_palette`); build applies it and re-picks no hues. `needs_color_plan` now triggers the resolve step, not a skill load. The colour craft nets that let the skill body drop from the hot path: the tools enforce away-kits / CVD / adjacency, and `dataviz-execution` re-checks colour on the render post-build. `dataviz-color` remains the standalone authority the select decision distils.
- **The explainer note moves off the render-bound build call into its own `explain` stage.** The accompanying note (an email's two lines, a figure caption, a Slack sentence) states the *finding*, not what the pixels look like - an LLM writes it from the data, the claim, and the caveat without seeing the chart. So it no longer loads `chart-explainer` into the build call. New `explain` stage (`EXPLAIN_SCHEMA`), shared by both pipelines, reads the insight artifact (the finding) and the select artifact (medium, `needs_explainer`) and never the build/render - so a driver runs it in parallel with build/execution, only when the plan ships with prose. With this, `chart-explainer` and (already) `dataviz-color`/`dataviz-precision` all leave the build call; the only conditional skill build still carries is `chart-annotations` (chart-only, because marks land at render coordinates).
- **Build conditionals are builder-specific: on-chart annotations can never enter a table build.** The builder skill already swapped by `select.builder` (`karthik-data-visualization` for a chart, `karthik-table-style` for a table, never both); now the *conditionals* differ too. `chart-annotations` places marks at data coordinates a render defines, meaningless for a table, so it is a chart-only conditional (`Stage.builder_conditional_skills`) and cannot be dragged into a table build. `chart-explainer` and `dataviz-color` stay builder-agnostic.

### Coalesce creation and repair into one construct process, split into idea and execution gates

Creation (`dataviz-orchestrator`) and repair (`dataviz-fix`) already converged on the same `select -> build -> refine` tail, duplicated as prose in both skills and as two near-identical stage tuples. This change makes that tail **one shared process** both front halves hand into, and splits the single `refine` stage - which conflated substance and craft - into two gates that run in order. The number of revision passes each gate runs is now the driver's / harness's budget, not a fixed cap baked into a skill.

- **New `dataviz-construct` - the shared terminal process.** Both front halves ("what to say and from what data") hand into `insight -> select -> idea -> build -> execution`. In `dataviz_mcp/stage_contracts.py` the `select`, `idea`, `build`, and `execution` stages are the *same* `Stage` objects in `REPAIR_PIPELINE` and `STORY_PIPELINE`; only `insight` differs, and only in the artifact it reads. This is the literal coalescing of the two old tails.
- **New `karthik-evidence-builder` - the insight stage.** Fills the long-standing skill-less `facts` placeholder. It computes the facts and names the **single headline claim plus candidate annotation claims from the data, before a form is chosen** - so headlines are insight-driven and checkable pre-render, and repair computes a fresh claim from the recovered data instead of inheriting whatever the source asserted. `INSIGHT_SCHEMA` supersedes the old `FACTS_SCHEMA` with `headline_claim` and `candidate_annotations`.
- **New `dataviz-idea-critique` - the pre-render gate.** Judges the plan (data / expression / insight / honesty) *before* anything is rendered - an LLM can tell a wrong chart from the plan and the data - and routes back to `insight` or `select`. Distinct from `dataviz-critique`, which reviews a rendered chart standalone and remains unchanged (still used at the repair `diagnose` step).
- **New `dataviz-execution` - the post-render gate.** Owns the craft check on the exact export (geometry, overlap, label-to-mark, colour contrast + CVD/grayscale, precision as displayed, the eraser test), leaning on `render_and_inspect_chart`. Carries the redesign flow check (a tidied re-render of the source form routes back to `select`).
- **Iteration count moved to the driver.** Removed the hardcoded "cap the loop at two passes" from the repair tail; each gate is a `find -> fix -> redo` unit and the pass count is the harness's budget. `REFINE_SCHEMA` renamed to `EXECUTION_SCHEMA`; new `IDEA_CRITIQUE_SCHEMA`.
- **`dataviz-fix` and `dataviz-orchestrator` reduced to their front halves.** Both keep only their entry stages (diagnose+extract; discover/contract/clean) and hand into `dataviz-construct` instead of re-describing select/build/refine. `chart-annotations` now receives the headline claim and candidate marks from the insight stage and ranks/words/places them, rather than originating the claim.

### Make the house rules bind when a weaker model runs the repair loop

The repair rules were already present and good, but they stopped binding when a cheaper / open-weight model drove `dataviz-fix`: such a run would skip the form-selection stage (re-rendering the source form more tidily instead of choosing a form cold) and, when the deterministic renderer was absent, fall back to a hand-rolled SVG/JS/Ghostscript path that emitted a dark, monospace, library-default chart. The fix is structural - close the routes by which a stage or a house default silently drops out - not new rules. `dataviz-eval` was intentionally left unchanged this pass; its reviewer calibration is being reworked from first principles separately rather than patched here.

- **`dataviz-fix` - stages are mandatory, not a strong-model luxury.** Reframed "run it as stages" so the ordered sequence (`diagnose+extract -> select -> build -> refine`) runs whether or not a driver splits the calls: separate calls per stage remain the default and right way, but a single-turn run must still walk every stage in order and may not skip one on the assumption another call did it. The `select` (form-choice) stage is now explicitly mandatory for every redesign - there is no diagnose-straight-to-build path, and the only stage any mode skips is stage 2, only for a literal `bounded-edit`. The build's conditional skill loads (`karthik-table-style` for tables, `dataviz-precision` for any build that displays numbers) are stated as mandatory-when-triggered, not optional add-ons.
- **`karthik-data-visualization` - House visual defaults as output properties.** New "House visual defaults" section: light background, proportional sans typeface (never a monospace/terminal face or unstyled library default), direct labels as the default identity route, and a claim-first title. These bind the finished export regardless of which renderer produced it, are verified at the render-and-inspect step, and are overridable only by an explicit prompt instruction or an established project/brand system - a renderer's default theme is not such a request. The default-background rule was tightened to match. The house typeface reaches the skill via an installed brand/voice skill or the prompt, not a hardcoded family.
- **Renderer fallback ladder, with a forbidden move.** Both `dataviz-fix` (build stage) and `karthik-data-visualization` now spell an explicit renderer order: the project's own renderer, else the deterministic `render_and_inspect_chart` tool, else ggplot2 + ragg, else a static renderer whose typography, palette, and background you configure by hand. A hand-rolled SVG/JS/terminal path that emits the forbidden dark/monospace/library-default look is never a rung on this ladder. If no available renderer can meet the house defaults, that is a failure to report (return the concrete gap and any earlier valid candidate), not a violating chart to ship.
- **`stage_contracts.py` - a form-decision field for the flow check.** `BUILD_SCHEMA` gained a required `form_built` string carrying the form the build implements (from the select stage's `design.chart_form`); a bounded-edit records the retained form and that it was retained. `dataviz-fix`'s refine stage gained a **flow check** that reads it: a build with no recorded cold form decision is a fatal flow violation (return to stage 2 and rebuild), catching a weak or single-turn run that silently skipped form selection instead of shipping it.
- **Precision tool audited, unchanged.** `recommend_precision` was verified against money and ratio columns and produces no excess digits; the earlier "excess digits" symptom came from the stage being skipped (so the tool was never called), which the stage-mandatory change above fixes. No code change.
- **Deferred:** a canvas/aspect-ratio calibration (inherit the delivery frame, not the source's mis-shapen canvas) was scoped but skipped this pass as cosmetic relative to the dark/monospace and form-collapse failures.
- Both `codex`/`claude` copies of `dataviz-fix` and `karthik-data-visualization` edited identically. `./sync.sh --no-pull --validate-only` green across all 18 skills; `pytest test_stage_contracts.py test_precision.py` → 38 passed (no test pins `BUILD_SCHEMA`'s required set, so the new field is safe).

### Standalone-skill hygiene: decouple skill prose from the repair/story harness

- Several skills carried the staged pipeline's wiring in their bodies - harness component names (`dataviz-fix`, the "form-selection stage"), schema field names (`design.colour_groups`, `exact_lookup_required`, `number_display_groups`, `needs_color_plan`), and a stale JSON "structured repair brief" - so they read as pipeline-stage configs rather than skills usable on their own. Reframed the coupling by *precondition* ("if an upstream decision already exists, obey it; else decide here") instead of by naming the harness, so each skill stands alone and still works when driven by `dataviz-fix` / `dataviz-orchestrator`. The wire-format field names now live only in `stage_contracts.py`, where code reads them.
- `dataviz-critique`: removed the dead `## Optional structured repair brief` JSON contract (the pre-staged `public_repair_contract` shape - `context_version`, `chart_count_hint`, `intervention`, `form_questioned` - superseded by `DIAGNOSE_SCHEMA`) and its two field-describing paragraphs, plus an orphaned `form_questioned`/`repair`-vs-`redesign` note; "two roles" reframed from "inside `dataviz-fix`" to standalone-review vs checker-against-an-existing-brief.
- `dataviz-precision`, `dataviz-brief`, `dataviz-color`, `dataviz-selector`: pipeline and field-name references reframed to precondition language.
- `karthik-data-visualization`: `## Optional audited repair contract` → `## Optional: audited repair plan`; dropped the deprecated "design contract" concept and the `dataviz-fix` path naming, kept the checklist.
- `dataviz-eval`: dropped the dead "design contract" evaluation input.
- `karthik-r-analysis-style`: removed a block of hardcoded machine-local exemplar paths (`Clover/…`, `elections/…/karnataka analysis 2023.Rmd`, etc.) that only resolved on the maintainer's machine.
- Prose only; no code, schema, or test changes. `./sync.sh --no-pull --validate-only` green across all 18 skills. `dataviz-fix` and `dataviz-orchestrator` are unchanged - they own the pipeline and correctly name it.

### Structured-text handoffs: run the staged pipelines on cheaper / open-weight models

- The staged `dataviz-fix` (repair) and `dataviz-orchestrator` (dataset-to-story) pipelines passed each stage's artifact forward as strict, deeply-nested JSON. That serialization broke cheaper / open-weight models, which are unreliable at valid JSON, so the pipeline could only run on a strong model. Almost every field in a stage artifact is reasoning content read only by the *next LLM stage* (which reads markdown fine); the only thing code must parse reliably is a handful of routing scalars.
- New `dataviz_mcp/handoff.py` (dependency-free): each stage now emits **markdown sections** (one per content field) plus, at the two `select` stages, a small **`routing` block** of `key: value` lines. `parse_routing` reads the routing block leniently and, for backward compatibility, also accepts a plain JSON object - so strong-model output still works. `render_handoff_spec` / `expected_sections` derive the prompt's section list from each stage's `output_schema`, which is retained as the machine-readable *content checklist*, not a wire format.
- `stage_contracts.py`: added `routing_fields` to `Stage` (the two `select` stages declare `builder` + the four `needs_*` flags), a `HANDOFF_FORMAT_PREAMBLE`, and a `Stage.handoff_spec()`; dropped the "Return the … artifact against the required schema" instruction from every adapter; `build_stage_adapter` now appends the handoff format and per-stage spec.
- `tester/local_runner.py`: `_read_builder_choice` now parses the routing block via `dataviz_mcp.handoff` and **wires all four conditional build skills** - fixing a pre-existing gap where `dataviz-color` / `dataviz-precision` were declared in the contract but never activated (only `chart-annotations` / `chart-explainer` were). Diagnose/select handoff files are now `.md`; the diagnose and select prompts request the structured-text handoff.
- `dataviz-fix/scripts/case_manager.py` (both surfaces): report validators now read through a tolerant `read_report` (strips code fences and trailing commas, extracts the outermost object) and the shared `nonempty_text` / `text_list` helpers coerce common cheaper-model shape slips (a number or singleton list for text, a lone string for a list, blank entries dropped) instead of rejecting - while keeping every semantic requirement. The internal `case.json` is still read strictly.
- Prose updated across both skills' `codex`/`claude` `SKILL.md`, `dataviz_mcp/README.md`, `docs/skills/dataviz-fix.md`, `docs/skills/dataviz-orchestrator.md`, and `docs/plans/staged-pipeline-contract.md`; the inaccurate claim that a driver "validates each handoff against `output_schema`" is corrected to the tolerant routing parse + content checklist.
- New tests: `dataviz_mcp/tests/test_handoff.py` (routing parsed from messy markdown, JSON fallback, fence/trailing-comma tolerance, garbled → defaults, bool coercion); `test_stage_contracts.py` gains routing-field, handoff-spec, and adapter assertions; `test_local_runner.py` covers the five-field routing parse and color/precision wiring; `test_case_manager.py` covers tolerant report parsing and helper coercion.

### Semantically appropriate colours: model-judged intent, tool-reconciled

- `recommend_colours` (MCP tool and core) gained `semantic_hints`: a per-series list of hard pins (`{"series_index": i, "colour": "#hex"}`) or soft hue families (`{"series_index": i, "hue_family": "blue"}`), each with optional `alternates` away-kits. The model owns the judgement of which series carries a colour meaning (loss reads red, ocean reads blue, a party/brand colour) and what its away kits are; the tool only reconciles. Category names never reach the tool - the model translates meaning to hue intent.
- Priority the tool enforces: (1) series stay distinguishable - `min_separation` is the near-hard bar; (2) meaning outranks accessibility - a soft family may reach a low-contrast in-family colour, honoured not vetoed (still flagged by `validate_palette`); (3) contrast/CVD/grayscale are soft. Collisions follow the football away-kit rule: home is kept for pins/`focal`/lower index, the clashing series takes its first clearing `alternates` colour, and with no clearing away-kit its home colour is kept and flagged `semantic_collision` - never silently reskinned. Un-hinted series fill by max-min separation. Hints make positions identity-bound, so the palette is no longer prefix-nested.
- A `HUE_FAMILIES` colour-word vocabulary maps hue names to wheel positions (grey matched by low saturation); it is colour vocabulary, not a semantic word→colour table, so no meaning is hardcoded.
- `dataviz-color` (both surfaces) and `docs/skills/dataviz-color.md`: new "Semantic colour" section - use it by default whenever a series carries a shared colour meaning, standing down only when the prompt, brand/style, audience (colour meaning is culture-relative), or accessibility (CVD) argues against it. Away kits documented as the collision remedy.
- New tests: soft family picks the in-family colour, hard pin lands at its index, an unmet family is reported while a full assignment still returns, an away kit is used when home colours collide, a collision with no away kit is flagged and both series stay placed, semantics can override the contrast gate, and the no-hints path keeps its prefix-nested behaviour.

### Weak-model deployment: disclose external gaps, carry the exact-lookup flag upstream

- Acceptance checks now declare a `validation_type` (`source_fidelity` | `external_validation`) in both `SELECT_SCHEMA` and its build results. `source_fidelity` checks are answerable inside the run (the artifact matches the source, the recovered data, or the plan); `external_validation` checks need ground truth outside the run (an exact denominator, an authoritative dataset, a methodology). Fixes a deployment failure where a weaker model, facing an `external_validation` requirement it could not satisfy, blocked the whole repair and produced no chart. Now an unavailable external validation is recorded `unknown`, disclosed as a residual limitation (a chart footnote), and the artifact is delivered regardless - the build and refine adapters state this, and `refine` reserves the `blocked` verdict for a genuine inability to produce any artifact.
- Moved the exact-vs-spread decision upstream. `SELECT_SCHEMA` gained a required `number_display_groups` array; each entry sets `exact_lookup_required` (with a required reason) per numeric display group at form selection. The build stage obeys the flag instead of inferring "is this an identifier?" from prose - a judgement a weaker build model made unreliably. `dataviz-precision` (both surfaces) and `docs/skills/dataviz-precision.md` document the provenance.
- New contract tests: select carries the exact-lookup decision per display group, acceptance checks split source fidelity from external validation, and a missing external validation never blocks delivery.

### Redundant quantitative axes and aspect-matched small-multiple grids

- `karthik-data-visualization` (both surfaces): generalized the "remove redundant scaffolding" rule so it applies to quantitative axes, not only identity axes/legends. When direct labels already carry the values, the axis, ticks, and gridlines that only repeat them are removed; a scale, baseline, or reference line is kept only when it performs a reading task the labels do not (estimation between marks, alignment, a threshold, comparison of unlabelled marks). The default is now to drop redundant scaffolding rather than keep it. Previously the removal imperative was stated only for the identity axis/legend, and the quantitative case was a soft "keep unless" clause that defaulted to keep - so builders direct-labelled every value yet still emitted a full quantitative axis and gridlines.
- `dataviz-selector` and `karthik-data-visualization` (both surfaces): tightened the small-multiples layout rule. The grid's proportions must track the delivery frame's aspect ratio (a wide frame takes more columns than rows, a tall frame the reverse), and the panel count must keep each panel legible at delivery size - reduce the number or move to a taller medium before shrinking panels. "Sized to the delivery medium" previously ruled out only single-row/single-column strips, not a tall grid dropped into a wide frame.

### Precision precedence and an auditable build record

- `recommend_precision` gained an `exact` flag (MCP tool and core). By default the spread rule governs every number; `exact=True` preserves every source digit for identifiers or a genuine exact-lookup requirement, and every result now carries an `exact_override` flag so the choice is explicit rather than a silent hand-format. `dataviz-precision` (both surfaces) and `docs/skills/dataviz-precision.md` document the precedence: spread rule is the default, exact digits are the exception, and an override must state its reason.
- Added `recommendations_used` to `BUILD_SCHEMA`: the palette and per-display-group `number_formats` the builder actually applied. Each number-format entry requires `exact_override` and a non-empty `reason`, so an exact-precision override can never be recorded silently, and `number_formats` is required so every numeric display group gets a precision decision.
- New contract tests: `recommend_colours` returns exactly `n_series` colours (colour_groups == palette size), the build result can record `recommendations_used`, and a number format cannot record a silent exact override. New precision tests cover the exact-override path.

### R analysis style: no raw SQL, right-assignment long chains, run-not-knit

- `karthik-r-analysis-style` (both surfaces) now bans raw SQL for data access. Database/large-data work goes through dplyr backends - `dbplyr`, `duckplyr`/DuckDB, `arrow` - with SQL strings allowed only for an unavoidable one-off DDL/config statement that has no dplyr equivalent.
- Made right assignment (`->`) the default for new long chains, so a pipe can be run partially line by line while exploring. Old notebooks' assignment style is still left untouched.
- Added an explicit run-chunk-by-chunk, never-knit rule: notebooks assume each chunk is executed one at a time in the console, and nothing that only serves a knitted output (`knitr::opts_chunk$set`, figure sizing/captions, cross-references) is added.

### Colour selection and significant-digit capabilities, as skills plus MCP tools

- Added two first-class capabilities the suite had only as scattered prose. `dataviz-color` (both surfaces) owns the colour decision for a specific graph - which colours to use and how to assign them - and `dataviz-precision` (both surfaces) owns significant digits for chart and table numbers. Both are wired into the build stage of `REPAIR_PIPELINE` and `STORY_PIPELINE` as conditional skills, gated on two new `SELECT_SCHEMA` flags `needs_color_plan` / `needs_precision_plan` that the selector sets, mirroring the existing `needs_annotations` / `needs_explainer` pattern.
- Backed them with four deterministic MCP tools. New `dataviz_mcp/palette.py`: `recommend_colours` picks and assigns colours from an available set (installed brand skill > in-context style > Okabe-Ito default) by max-min separation and background contrast, pins a focal colour, and reports shortfalls; `validate_palette` scores WCAG background contrast, adjacent-series distinctness, colour-vision-deficiency (deutan/protan/tritan) and grayscale, each finding with a nudge; `extract_palette_from_image` samples a source chart's dominant hues (Pillow) as a repair prior. New `dataviz_mcp/precision.py`: `recommend_precision` derives a single uniform rounding place for a column from its spread (`place = floor(log10(max-min)) - (target_steps-1)`), never fabricating precision. All registered in `dataviz_mcp/server.py`.
- Extracted the WCAG luminance/contrast maths out of `dataviz_mcp/inspection.py` into a shared `dataviz_mcp/color_math.py` (same names, no behaviour change) so the inspector and the palette tools share one implementation; added hue/lightness, CVD-simulation, and grayscale helpers there. New tests: `test_palette.py`, `test_precision.py`, `test_color_math.py`, plus the tool-set assertions in `test_server.py`.
- Kept the new skills as the authority and left `karthik-data-visualization` (colour) and `karthik-table-style` (precision) pointing to them with a one-line reference rather than duplicating the full ruleset. WCAG stays a soft diagnostic, not a hard gate.
- Made colour count explicit and encoding-driven. Added `design.colour_groups` (integer) to `SELECT_SCHEMA`, set by the select stage: the **maximum number of series that share a single panel** and must be told apart by colour - a property of the form, not the total category count. N lines in one panel need N; small multiples with k lines *per panel* need k (the same k colours reused across panels); small multiples with one line per panel, direct labels, or position carrying identity need 0; focal-plus-grey needs 1. `needs_color_plan` is gated on `colour_groups >= 1`, and `dataviz-color` reads `colour_groups` as its `n_series`.
- `recommend_colours` now returns an **ordered, prefix-nested** palette (`ordered_palette`, `prefix_nested`): built by farthest-first traversal so the first *m* colours are themselves a good *m*-colour palette. A panel with fewer series than the maximum uses the first that many colours, and the mapping stays consistent across panels of a small-multiples grid.

### Inspector no longer false-fails in-panel labels as legend collisions

- Fixed a geometry-gate bug surfaced by an end-to-end run: `passes_geometry_checks` came back false for a clean ggplot dumbbell whose only "defect" was two `legend_collisions`. The flagged legend had the exact bbox of the plot panel. Cause: ggplot >= 3.5 lays out a `guide-box-inside` cell spanning the whole panel; with `guide="none"` it holds a `zeroGrob`, but the ggplot layout adapter (`dataviz_mcp/rendering.py`) still emitted it as a panel-sized legend, so every in-panel direct label registered a false legend collision and blocked the pass. The top-level cell loop now skips empty `guide-box*` cells, mirroring what the panel-child capture already did for `zeroGrob`/`nullGrob`. Regression test `test_guide_none_does_not_emit_phantom_panel_legend` renders a `guide="none"` chart with an in-panel label and asserts no phantom legend. (A running MCP server must restart to pick up the change.)

### Staged pipelines that carry only the skills each step needs

- Ended the single mega-prompt. The old `dataviz_mcp/public_repair_contract.py` discovered every `<skill>/codex/SKILL.md` and appended all of them into one creator adapter, so a build call carried brief, extract, critique, selector, table-style, powerpoint, cleaning, analysis-planner and eval at once. Long single-context runs rot. Replaced it with `dataviz_mcp/stage_contracts.py`: a provider-neutral contract defining two pipelines as ordered `Stage` objects - `REPAIR_PIPELINE` (diagnose+extract -> select -> build -> refine) and `STORY_PIPELINE` (discover -> contract -> clean -> facts -> select -> build -> refine). Each stage names the smallest skill subset it needs, the JSON handoff schema it receives, the schema it emits, and a focused adapter.
- `stage_skill_bundle(stage, builder, active_conditions)` reads only that stage's skills - never the whole repository - which is the context-rot fix; `build_stage_adapter` prepends the shared guardrails and the stage's instructions. The build stage's builder skill (`karthik-data-visualization` for a chart, `karthik-table-style` for a table) is chosen from the previous stage's `builder` output, and `chart-annotations` / `chart-explainer` load only when the select artifact asks for them. The regression guard in `dataviz_mcp/tests/test_stage_contracts.py` asserts each stage bundles only its named skills and none of the others.
- Repurposed `dataviz-fix` (both surfaces) into the staged **repair** orchestrator and refactored `dataviz-orchestrator` (both surfaces) into the staged **dataset-to-story** orchestrator. Each is written as a sequence of separate calls, one per stage, and points at `stage_contracts.py` as the source of truth for skill subsets and handoff schemas rather than duplicating them. `dataviz-fix` keeps `case_manager.py` for loop state and telemetry. `facts` is a named placeholder stage until `karthik-evidence-builder` exists.
- Broke the tester's monolith. `tester/local_runner.py` no longer runs one creator pass holding every skill; it drives the repair pipeline as separate scoped codex calls - diagnose (brief+extract+critique) -> select (selector) -> build (the chart or table builder skill the select artifact chose, plus the installed writing skill) - each opening only its stage's skills via `stage_contracts`, with the diagnose and select JSON artifacts passed forward to build. The blind reviewer stays a separate call. New runner tests assert the build call carries the builder skill but not the diagnosis or selection skills, and that the diagnose call carries neither.

### Small multiples that carry magnitude, and forms that carry every message

- Added three generalised rules after a repair returned a legible-but-thin small-multiples grid: near-flat panels with no numbers, a residual "Others" bucket leading the grid, and the total-growth message dropped because the breakdown alone was built. Each miss was encoded as the underlying principle, not the OpenRouter specifics.
- `karthik-data-visualization`: a shared or compressed scale buys comparability at the cost of resolution - any series well below the axis maximum flattens toward the baseline and its level stops being readable. When a needed value cannot be resolved from the scale, put the number on the mark (endpoints or focal value) before abandoning the shared scale or adding a second one. Framed around scale-vs-labels, so it covers a small series under a dominant one, a low panel in a grid, or a sparkline - not one chart form.
- `karthik-data-visualization`: a residual/catch-all bucket (Other, Misc, Unclassified, remainder) aggregates the un-named and carries little information per unit of size; never give it the focal colour or the first slot in any ordering (first bar, panel, or labelled line) even when largest. Emphasis and the reader's first look go to named, interpretable categories.
- `dataviz-selector` (hard guardrail): a form must let every brief message be read off it, and one form rarely carries both an aggregate and its decomposition - a breakdown shows the parts but not the sum, a total shows the sum but not the parts. When the brief needs both, pair a totals view with the breakdown; check each message against a visible element before finalizing and treat a message with no element as dropped, not a detail.

### Tables as a first-class visualization

- Added `karthik-table-style` (both surfaces, byte-identical): the table twin of `karthik-data-visualization`. It owns table craft as generalised heuristics - emphasis as scarce ink, right-aligned decimal-point alignment with decimals equalised down a column, precision keyed to the smallest meaningful difference, content-sized columns, minimal rules and whitespace grouping, tabular figures, and conditional formatting scoped by column, row, or whole table. `gt` for delivered HTML tables; `grid`/`tableGrob` for the gated raster. The suite goes from fifteen to sixteen skills.
- Extended the table-craft principles against the literature (Schwabish's *Ten Guidelines for Better Tables*, Few's *Show Me the Numbers*): promoted row/column ordering for the reader's task to a first-class principle, added explicit header-row differentiation, row grouping with set-apart totals, orienting the main comparison down a column (portrait), and an inline micro-visualization principle (in-cell bars and sparklines as the strong-channel form of a table-as-visualization, preferred over heat shading when the task is comparison rather than hot-cell spotting). Generalised the precision principle to significant digits in both directions: rounding to the left of the decimal point (ending large numbers in zeros - tens, hundreds, thousands) when the trailing digits carry no signal, not only trimming decimals to the right.
- Elevated table-vs-chart in `dataviz-selector` from a passing aside to an explicit "Table or chart?" decision, keyed on the reader's task: exact lookup, few rows, non-commensurable values, or reference/monitoring use lean table; a pre-attentive shape, trend, or comparison leans chart. A table verdict routes to `karthik-table-style`, and a table is now named a legitimate cold verdict inside a repair.
- Added a table exit to `dataviz-fix`: cold selection may return a table, which is then built with `karthik-table-style`, delivered via `gt` (or markdown/HTML), and gated through the grid/ragg raster - the step-5 checker reading alignment, decimal alignment, overflow, and font size instead of axis and baseline.
- Extended the MCP render path so `render_and_inspect_chart` accepts `content="table"`: an `.R` source returning a gtable (`gridExtra::tableGrob` or `gt::as_gtable`) is drawn through the existing `ragg` path with no headless-Chrome dependency, capturing every cell's text, font size, and background fill at its exact gtable-track bounding box. The canvas shrink-wraps to the table's measured natural size (plus a small even margin) instead of centering a small table in a fixed 16:9 frame, so there is no wasted whitespace and the geometry offsets stay exact. `resolve_tracks` now guards all-fixed track widths, and `probe_renderers` reports a `table_rendering` capability plus `gridExtra` presence. Table geometry coverage is marked honest: cell boxes and text are exact; decimal-point alignment and in-cell overflow stay a visual read.

### Unrecoverable labels are not grounds to drop a dimension

- Sealed a remaining crack in the anti-drop guardrails after a hosted repair collapsed a many-series stacked chart to a single total by a new route: not "the values are unreadable" (already blocked) but "the legend names fewer categories than the chart encodes, so the categories can't be recovered". Extended the "difficulty of recovery" rule in `dataviz-brief` and `dataviz-critique` (both surfaces) to cover a category's *identity*, not only its *value*: an unmappable colour or an incompletely-naming legend argues for a better form, never for deleting the dimension. When some labels can't be recovered, keep the categories and mark the unrecovered ones generically. `dataviz-extract` now lists one member per visually distinct series, naming what it can and labelling the rest generically, and never shrinks the category count to only the named series - a missing label is not a missing category.

### Repair flow restructured to forward design

- Restructured the `dataviz-fix` repair flow so it no longer starts by critiquing the source chart. Critique-first anchored every repair on the existing image, so the path of least resistance was always "re-render the source form, tidied" - which failed a many-series stacked chart three times in a row (dropped the categories, dropped them with a justification, then kept them but re-rendered the same stack). Prose guardrails could not overcome the ordering, so the fix is structural: extract intent and data first, then choose the form cold with the source form removed from the room.
- New order: (1) INTENT via `dataviz-brief`, (2) DATA via `dataviz-extract` in parallel, (3) SELECT via `dataviz-selector` run cold on intent+data, (4) BUILD, (5) CRITIQUE as a downstream checker, (6) one blind `dataviz-eval` subagent. The one-chat/one-spawn economics and the two-pass checker cap are unchanged.
- Added `dataviz-brief`: a new skill that opens a repair by extracting the intent - key messages and required content, explicit drops (in message terms), audience and medium, story, authoritative prompt constraints, thin keep-notes, and an explicit `bounded-edit` vs `redesign` mode. It now owns "preserve the message, not the form" for the repair. The edit-vs-redesign fork lives in its output: a bounded literal edit stays anchored to the source form and skips selection; everything else, and the default when unsure, reopens the form.
- Added `dataviz-extract`: a new vision skill that reads the full period-by-category table (a value for every period and every category/series/stack) out of the source image, so any chosen form can be built from data rather than traced from the picture. Difficulty of reading a value is never grounds to drop the category it belongs to.
- Promoted `dataviz-selector` to the forward-design engine at step 3, run cold: the source chart's form is not an input and gets no vote, and there is no "unless the source form is clearly correct" escape hatch in the redesign path. A many-series stack whose message is per-series comparison becomes small multiples or direct-labelled lines on the selector's own reasoning.
- Reduced `dataviz-critique` in the repair path to a downstream checker (step 5): it verifies the built candidate carries the brief's intent and is a good chart (mechanical + semantic), without re-deriving the key messages or reopening the form choice unless a message genuinely fails. Its standalone "what's wrong with this chart?" use is unchanged, and it keeps the key-messages reasoning for that path.
- Both new skills ship both surfaces (`codex` and `claude`, byte-identical). Rewrote `docs/design/dataviz-fix-repair-flow.md` for the new flow and added `docs/skills/dataviz-brief.md` and `docs/skills/dataviz-extract.md`; updated the skill docs, folder READMEs, and root README.
- De-overfit pass on the behavior files: removed the literal `a16z` / "ten models" / "model mix" references from `dataviz-brief`, `dataviz-extract`, and `dataviz-critique`, generalising them to N-series / multi-category language, and added non-stack examples (dual-axis, map-for-ranking, over-fine pie) so "preserving the message is not preserving the form" reads as a general principle rather than a stacked-bar rule. The a16z case history stays in DEVLOG and the design note, where it belongs.

### Graphical integrity in selection

- Generalised the lone "bars start at zero" rule in `dataviz-selector` into a graphical-integrity principle (Tufte's lie factor): the size of the visual effect should match the size of the effect in the data - a common untruncated baseline for length, no area or volume for a one-dimensional quantity, no dimension the data lacks (3D, perspective). Bars-at-zero is named as one instance. The selector already carried most Tufte selection principles (comparison-first, simplest form, small multiples, showing the observations); this closes the integrity gap.

### Perceptual grouping (Gestalt) principles

- Added a "grouping and emphasis" principle to `karthik-data-visualization` naming the Gestalt laws as design tools: proximity/common region (group), similarity (same-kind signal; never link unrelated series), connectedness (a line or directly placed label binds more strongly than a shared colour - the real reason direct labels beat legends), enclosure (a quiet alternative to arrows), and figure-ground (one focal element against muted context). Plus a preattentive rule: exactly one channel should make the most important thing pop without search. Two of these (proximity, figure-ground) were already applied in practice; the addition organises them as tools and folds in the missing three (similarity, connectedness, enclosure).
- Added the selection-facing half to `dataviz-selector`: let perception group and link, not just colour - prefer directly labelled and connected forms to a colour the eye must match, use panels/spacing/enclosure to separate groups, keep one focal element as figure, and do not give unrelated series a similar encoding. This puts the perceptual reasoning where the form and encoding are chosen, not only where they are styled.
- Confirmed `karthik-data-visualization` is invoked in the repair build step (`dataviz-fix` step 4), so these principles reach the fix workflow.

### Chart-selection and reconstruction-honesty principles

- Added the Cleveland-McGill / Tufte channel-matching principle to `dataviz-selector`: match the visual channel to the job the data does, and give the reader's main comparison the most accurate channel (position on a common scale and length read magnitude and trends best; hue carries identity; area, angle, and colour intensity are for rough proportion, emphasis, or spotting regions, not for values a reader must compare). When the main quantity sits on a weak channel - a value read off colour, a trend read off shading, a size compared by area - move it to a stronger one. Stated as a general encoding principle with several data-type examples, deliberately not framed around any one chart form. Prompted by a repair that correctly abandoned the source stack but then encoded the per-series trajectories as colour intensity.
- Dialled back the "values are approximate" signalling across `dataviz-extract`, `dataviz-fix`, `dataviz-brief`, `dataviz-critique`, and `chart-explainer`. Reconstructing a chart from an image is self-evidently approximate; announcing it on the chart or repeating it through the brief adds no information. Kept the real rule - never fabricate precision (no unsupported digits, no rounding toward rounder-sounding numbers) - and removed the mandates to label every screenshot-derived value "approximate" and to stamp approximate-disclaimers as chart furniture. At most one plain source line, only where the medium expects one.

### Platform separation

- Made the public creator contract discover every top-level `<skill>/codex/SKILL.md` and assemble itself from the current repository without a per-skill allowlist. It exposes the core Git revision, discovered paths, fingerprint, and an explicit single-creator adapter. Editable public-site deployments now pick up added, renamed, removed, or revised skills after their normal restart instead of silently retaining an older handwritten prompt.
- Removed the embedded handwritten public-creator fallback. The contract now fails closed when the canonical repository skills are unavailable.
- Removed the client-specific release-guard plugin, installation surface, state paths, identity defaults, attachment syntax, deployment instructions, and host checks from this repository.
- Kept the reusable independent-review workflow, case state machine, Codex and Claude skill surfaces, and MCP server client-neutral.
- Moved the client adapter and host deployment workflow to the client repository that owns them.

### Repair flow redesign

- Rebuilt the `dataviz-fix` default flow around one chat and one spawn: a single-pass source critique and an in-context checker loop (capped at two passes) run in the current session, and exactly one blind `dataviz-eval` subagent runs once on the converged candidate. This removes the slow, unbounded independent-review loop while restoring a real blind read at bounded cost.
- Made the input image non-sacred but the prompt authoritative: reconstruction may redesign freely against the image and biases toward redesign, while every prompt instruction (chart type, annotations, what to fix, wording, style) must survive the process.
- Wired `dataviz-selector` (default-on unless the form is clearly correct) and `chart-annotations` into the reconstruction step; the annotation skill had been dropped from the flow. Annotation is a judgment call - the skill is invoked and decides whether any mark clears the bar, rather than annotating by default.
- Made headline and subhead authorship explicit in reconstruction: title claim from `chart-annotations`, style from `karthik-data-visualization`, voice from the installed writing skill. There is no dedicated headline skill and none is added.
- Scoped the eval brief to the rendered artifact plus prompt, inferred style, headings, and intended message - not the source image, maker diagnosis, or rendering code - to keep the read blind.
- Made the installed writing or brand-style skill a conditional dependency, invoked only when available.
- Strengthened data inference: step 1 must infer the full period-by-category table (a value for every period and every category/series/stack the chart encodes), not just totals or the envelope. Fixes charts where the category breakdown was silently dropped.
- Added a "key messages and required content" judgment to `dataviz-critique`: from the source it now names the one or few messages the chart must carry, the content each message requires, and - explicitly, with a reason - any information dropped as not key, plus whether the messages need one chart or several. Added to the reader-facing template and the audited JSON contract (`key_messages`, `dropped_as_not_key`, `chart_count_hint`).
- Added two guardrails on the key-messages judgment after a run dropped the model categories with a plausible-sounding reason ("many thin stacked segments and long legend", "without inventing unreadable category precision"): the source's form declares its messages (a stacked/multi-series/faceted chart has the category comparison as a key message, so collapsing it to a total drops a key message), and difficulty of recovery - approximate screenshot values, crowded legend, "unreadable precision" - is never grounds to drop a dimension, only to pick a better form (small multiples, direct-labelled lines, top-N plus "other"). Source illegibility triggers a redesign, not deletion.
- Added a third guardrail after a run kept every category but re-rendered the same many-series stacked bar (the form that makes model-by-model comparison illegible): preserving the message is not preserving the form. The data must survive; the encoding must not, and often should not. When the source form is the reason a key message is hard to read, changing the form is the repair - a many-series stack whose message is per-series comparison becomes small multiples or direct-labelled lines, not a tidier stack. Tightened the `dataviz-selector` trigger in `dataviz-fix` so a many-series stack is never treated as "clearly correct" enough to skip selection when the message is per-series comparison or trajectory.
- Reframed information preservation in `dataviz-fix` as that judgment rather than a keep-everything rule: reconstruction carries every key message with its required content (possibly across several charts - a whole-and-parts split) and honours the critique's explicit drop decisions. What must survive is the messages, not every mark; silent drops are the failure, reasoned drops are fine. Preservation is owned by the critique and the rebuild, not the later eval, which stays final-image-only. Retired the abstract "preservation mapping" framing.

### Repair reliability

- Removed mandatory chart-dimension selection and value-precision status reporting from the repair contract; renderer profiles and internal evidence safeguards remain available without adding user-facing ceremony.
- Removed repair-stack overfitting: fixed critique and redesign quotas, forced structural changes, chart-family-specific audit zones, and a Matplotlib-only creator prompt. Critique depth, renderer, chart regions, and change class now follow the evidence and delivery conditions.
- Added one bounded creator critique before building and one focused critique of the first export, with general checks for typography hierarchy and redundant identification or scale elements. These checks stay inside the creator stage and do not reopen the independent-review loop.
- Replaced the default contract-and-review loop with an output-first repair path: build, inspect once, and deliver the best valid artifact even when MCP or independent review is unavailable.
- Removed default candidate, elapsed-time, and stalled-evaluation caps. Explicit user-supplied budgets remain available for audited runs.
- Aligned the packaged public repair contract with the skill: the default stage is now creator-only, while planning and independent review are explicitly optional.
- Narrowed the default test suite to core MCP behaviour and marked the case manager and local tester as explicitly audited tools rather than the normal repair route.
- Documented that `dataviz-eval` is a formal optional audit whose strict gates can block `Send` and create unnecessary loops when inserted into ordinary repair.
- Kept structured contracts, blind review, and case logging available for explicitly audited or high-risk work instead of imposing them on every repair.
- Kept honest status labels: unreviewed or partially inspected artifacts are delivered as such rather than being hidden or falsely approved.

### Workflow and skill generalization

- Reworked the visualization skill family around explicit ownership and handoffs: planning → cleaning → question generation → selection → construction → annotation → explanation → critique/repair → independent evaluation.
- Generalized chart-selection, annotation, explanation, and critique guidance so recommendations depend on the analytical question, evidence, audience, medium, density, accessibility, and delivery constraints.
- Removed example-specific and overfitted defaults, including fixed chart-type blacklists, mandatory annotation counts, fixed explanation lengths, named-domain assumptions, and universal legend or interaction rules.
- Added semantic checks for measure meaning, time boundaries, universe and denominator, units, claim strength, and likely reader interpretation.
- Kept Codex and Claude skill surfaces synchronized.

### Verification

- `./sync.sh --no-pull --validate-only`
- `./sync.sh --no-pull --surface claude`
- `./sync.sh --no-pull --surface codex`
- `git diff --check`
- `pytest -q dataviz-fix/tests` — 23 tests passed

All notable public changes to this repository are recorded here.

## 2026-08-15

### Added

- Added a local stdio MCP server with three mechanical capabilities: render a trusted Matplotlib builder into a versioned bundle, inspect the exact raster with renderer geometry, and compare two inspected revisions.
- Added layout metadata for plot bounds, text and annotation boxes, line paths, legends, and data-to-pixel transforms. Inspection reports clipping, canvas overflow, annotation collisions, annotation-series intersections, text margins, and long unwrapped labels.
- Added deterministic fixtures for each failure mode plus an end-to-end coffee-price annotation repair that fails its first inspection and passes after a placement-only revision.

### Changed

- Extended repair-loop cases to preserve render manifests, chart specs, layout metadata, and artifact-hashed inspection reports. Independent evaluations must reference the same inspection hash when one exists.
- Updated the local runner to attach inspection evidence before blind review. Metadata-aware builders receive complete geometry checks; raster-only candidates retain explicit unknowns.
- Added minimal orchestrator, evaluator, and fixer instructions requiring exact-artifact inspection without moving analytical or visual judgement into MCP.
- Documented the architectural boundary, hash/version flow, tool contracts, Codex and Claude Code setup, supported geometry, honest unknown states, repair sequence, and end-to-end test procedure.
- Tightened generation and repair after rebasing the MCP work onto the generalized skill stack: Matplotlib output now uses the metadata-producing renderer when available, and the explicit repair sequence records the bundle and inspection before blind review.
- Added state-machine enforcement so mismatched internal metadata is rejected and a reviewer cannot issue `Send` while known deterministic defects remain. Incomplete coverage can still be assessed visually but is never presented as a deterministic pass.
- Expanded the coffee regression through the real case state machine: bad geometry reaches `Revise`, the placement-only repair reaches `Send`, and the exact repaired artifact becomes current.
- Removed a client-only runtime assumption. Codex and Claude Code now resolve their own installed case-manager path, retain the returned case id, and use the same versioned workflow.
- Completed the test extra with the local tester's FastAPI dependencies so `pip install -e ".[test]"` can run the repository's configured full suite on a clean host.
- Clarified that the MCP renderer is a backend adapter rather than a style system. Project-native renderers are preserved, new Karthik-style static charts prefer R/ggplot2 when available, and metadata support cannot justify translating a sound chart into default-looking Matplotlib.
- Reworked the root README into an agent entry point with generation and repair reading paths, Codex/Claude installation, the two-part skills-plus-MCP setup, current renderer limits, security boundaries, and direct links to deeper contracts.
- Added repo-local Codex and Claude instructions for Karthik's default validate → commit → push workflow, with explicit safeguards for third-party clones, unrelated changes, test failures, and remote divergence.

## 2026-08-12

### Changed

- Converted concrete intake edits and preservation requirements into a structured change contract that the independent reviewer must test directly.
- Made narrow repairs scope-aware: changed regions face the full release standard, untouched regions are checked for preservation and regressions, and unchanged pre-existing defects outside scope are recorded separately instead of broadening the required edit.
- Added explicit user-over-evaluator precedence. Later feedback can supersede a conflicting carried evaluator action, and reviewers cannot retain or restore an element the user asked to remove.
- Added regression coverage for preservation checks, intake change checks, evaluator-action supersession, and local creator/reviewer scope instructions.
- Made shared-key replacement panel-complete: intake checks enumerate repeated instances, creators apply the edit across every applicable panel or facet, and reviewers count each expected replacement rather than passing the first complete panel.

## 2026-08-11

### Added

- Added a bounded repair state machine with explicit build, blind review, context reveal, revision, redesign, user review, blocked, stopped, and accepted states.
- Added versioned context for audience, purpose, question, hypothesis, message, medium, delivery conditions, source notes, preservation rules, accessibility, brand, tooling, and output constraints. Each value records whether it came from the user, an inference, or remains unknown.
- Added configurable iteration, elapsed-time, token, cost, and no-progress stops; original/current/best artifact preservation; structured feedback checks; and per-stage usage telemetry.
- Added a local FastAPI case console for chart upload, context changes, feedback, manual candidate comparison, budgets, stop/resume, and history.
- Added an opt-in local Codex runner that performs one ephemeral creator pass and one separate blind reviewer pass per click against the checked-out skills. It cannot start an open-ended autonomous loop.
- Added measured cycle-token estimates and preflight budget checks. Completed artifacts and reviews are still preserved when one provider call crosses its estimate.
- Added regression tests for loop termination, duplicate artifacts, changed context, reviewer sequencing, budgets, telemetry state, file validation, artifact delivery, and the tester API.
- Added the staged roadmap for local testing, private deployment, and a possible public bring-your-own-key beta.

### Changed

- Changed the repair loop so an unchanged artifact cannot trigger another evaluation under the same context, repeated failures pause for human input, and every stop retains a useful next candidate.
- Changed user corrections from loose prompts into observable acceptance checks while preserving the original wording.
- Changed the local runner so the wrapper, rather than either model, records candidate and verdict transitions. This keeps telemetry attached before the transition and prevents the agents from advancing extra states.
- Tightened `dataviz-eval` after an accepted live repair: quantitative axes, ticks, gridlines, baselines, and reference lines must each perform distinct reading work. Direct values do not automatically ban a scale, but redundant default scaffolding can no longer pass as neutral decoration.

## 2026-08-10

### Added

- Added `dataviz-fix` as a public Codex/Claude skill for repairing pasted charts through repeated user feedback, preserving every revision, and routing reusable lessons back to the owning skill.
- Added `case_manager.py` to keep the original chart, revisions, feedback, accepted artifact, skill hashes, and post-acceptance diagnosis together as one case packet.
- Added `dataviz-eval` as a public Codex/Claude skill for deciding whether a rendered chart is ready to send or needs another inspect→revise cycle. It captures the repeated failure modes we kept seeing in chart repair: clipping, overlap, whitespace imbalance, export-vs-viewport mismatches, and thumbnail/chat legibility.
- Added human-facing docs for `dataviz-eval` and surfaced it in the documentation index.

### Changed

- Rebuilt `dataviz-eval` from a render-readiness checklist into a full artifact and creator-system evaluation framework. It now uses expert and audience blind reads, hard gates for evidence and intended meaning, `Send / Revise / Redesign / Not evaluable` verdicts, concrete chart-spec operations, a reusable failure taxonomy, and golden-set regression guidance.
- Added repair-session calibration cases and documented the framework's debt to Vikram Nayak's Fifth Elephant 2026 talk, *Measuring “good” when your agent's output is subjective*.
- Integrated the rebuilt evaluator into the full `dataviz-fix` pipeline. Every rendered iteration now receives a recorded evaluation scope, six gate results, verdict, failure codes, and minimum pass set before it is sent or revised.
- Tightened the repair pipeline after the first live run: media attachments are now mandatory, HTML cannot masquerade as the delivered artifact, every iteration must be evaluated, requested edits receive literal element checks, legend-to-mark colour mappings are verified, and skills cannot be edited before chart acceptance.
- Added stacked-form and colour rules from the same live case, then generalized them: precise component patterns require aligned baselines, direct labels support lookup rather than visual comparison, and every essential colour must remain perceptually distinct from its background and neighbouring encodings.
- Expanded the colour rules into a Tufte-compatible system: colour must have an analytical role, scale types must match the data, focal saturation must follow information hierarchy, mappings must remain stable, key distinctions need a second channel, and practical WCAG targets guide text and small-mark contrast without mechanically constraining large fills.
- Fixed `dataviz-fix` packaging so the referenced `case_manager.py` runtime ships in fresh clones and client installs. Validation now rejects missing or git-ignored referenced scripts.
- Updated root and skill-documentation indexes for the full thirteen-skill set.
- Updated `dataviz-fix` so the inspection step is explicit about the inspect→revise→render loop, and so the companion-skill list now includes `dataviz-eval` as the dedicated evaluation gate.
- Updated `karthik-data-visualization` and `dataviz-selector` to carry the latest non-overlap, geometry-first, and thumbnail-first guidance that came out of the repair loop.
- Separated chart creation from release review after a live repair loop self-approved three visibly broken exports. The workflow now sends each recorded artifact to a fresh independent reviewer, and `case_manager.py` accepts only a structured report tied to the artifact hash.
- Added five general release checks—visual integrity, relationship traceability, spatial economy, encoding semantics, and delivery robustness. These are chart-agnostic outcomes, not hard-coded layouts, palettes, margin thresholds, or fixes for one example.
- Changed the colour default from “always create one focal item” to neutral equal-status marks unless the question, evidence, or user establishes a focal item.

## 2026-08-03

### Added

- Added `chart-explainer` as a public Codex/Claude skill for writing the two-line note that travels with a finished chart or table into an email, notebook, or message. Enforces a claim with an anchored number plus one payoff, requires numbers to be computed from the data rather than read off the image, treats "nothing here" as a legitimate output, and refuses to smooth a batch of exploratory plots into a narrative. Ships a calibration example bank mined from Karthik's Mint columns and analysis notebooks. Also fires on requests to build an exploratory notebook, where the two-line notes go in markdown under every plot chunk as part of the deliverable.
- Added `chart-annotations` as a public Codex/Claude skill for deciding what a chart should mark, ranking competing annotation candidates, wording the label, and placing it.
- Added `karthik-r-analysis-style` to the repo as a public Codex/Claude skill. It previously existed only as installed files under `~/.claude/skills` and `~/.codex/skills`, with no source copy, so it could not be reviewed or versioned with the rest. Its `references/` folder ships inside each surface directory because the skill reads those files at runtime.
- Added human-facing docs and repository navigation entries for the new skills.

### Changed

- Cross-referenced `chart-explainer` from `karthik-r-analysis-style`, so a request to build an exploratory notebook produces an after-plot note under every plot. The existing note examples in that skill were all lead-ins; nothing covered what a plot turned out to show.
- Mirrored the live Claude description into `metadata.claude-description` on the Codex side for `chart-annotations`, `dataviz-orchestrator`, `dataviz-selector`, and `karthik-data-cleaning`, where the two had drifted apart. Documentation-only; no behaviour change.
- Updated `dataviz-orchestrator` to call `chart-annotations` at the charting step, alongside `karthik-data-visualization`.
- Revised `chart-annotations` after testing it on three real charts. Added: derive annotation coordinates from the data instead of hand-typing them; a "when nothing clears the bar" section establishing that no story means no annotation, with the absence stated in the title and context layers distinguished from annotations; a higher bar for derived features such as scanned breakpoints and fitted slopes; the concentration check now gates the title as well as the annotation; orienting labels treated as a separate class outside the annotation cap; and axis headroom reserved for label text before rendering.
- Revised `chart-annotations` again after a second round of testing on three fresh charts. Added: numbers and comparative words in labels must be computed rather than typed; split points chosen by eye are derived features and need the same validation as scanned ones; derived coordinates must be offset into whitespace, since a cluster centroid is the worst available position; title and annotation must make the same claim; contrast pairs count as one annotation and share weight; and label headroom applies to every panel edge, not only the right.

## 2026-07-19

### Changed

- Reworked `karthik-powerpoint-style` title guidance: slide titles are plain claims, concept labels, or direct questions - not crafted aphorisms or "X, not Y" one-liners. Added a "Slide titles" section with good and banned examples, and softened the old "make the title an analytical claim, not a topic label" step that pushed toward crafted headlines.
- Added a "Slide bodies" section: bullets or one short line, 3-5 points, no academic numbered procedures.
- Added "Start from Karthik's own material": reuse his decks/blogs verbatim and lift real images from `.pptx` `ppt/media/` rather than paraphrasing or re-creating them.
- Added a "Workshop / facilitator cue-card slide" pattern: during hands-on exercises the slide face carries only a plain title and a `time · artifact` anchor, with detail in facilitator notes.
- Updated `docs/skills/karthik-powerpoint-style.md` to match.

## 2026-07-03

### Added

- Added `dataset-question-generator` as a public Codex/Claude skill for profiling raw datasets and producing fresh, visualisable analysis questions before planning or charting.
- Added `karthik-r-analysis-style` to the repo as a public Codex/Claude skill. It previously existed only as installed files under `~/.claude/skills` and `~/.codex/skills`, with no source copy, so it could not be reviewed or versioned with the rest. Its `references/` folder ships inside each surface directory because the skill reads those files at runtime.
- Added human-facing docs and repository navigation entries for the new skills.
- Added `karthik-data-cleaning` as a public Codex/Claude skill for context-sensitive tabular data preparation before analysis, modelling, and charting.
- Added missing Codex/Claude subfolder README files for newer skills.
- Expanded README coverage across skill folders, surface folders, docs folders, and public reference/script directories so the MIT repo is navigable from GitHub.

### Changed

- Updated `dataviz-orchestrator` so the full dataset-to-visual-story loop now explicitly includes contextual data inspection, cleaning, reshaping, joins, and validation.
- Updated `dataset-question-generator` and `karthik-analysis-planner` to hand off to `karthik-data-cleaning` when the raw source needs cleaning before the question or metric is trustworthy.
- Updated sync docs for metadata-only validation and single-surface installs.

## 2026-06-30

### Added

- Added `karthik-analysis-planner` as a public Codex/Claude skill for turning natural-language data questions into analysis contracts before coding, charting, or prose.
- Added human-facing docs for the analysis planner and updated repository indexes/install notes.

## 2026-06-25

### Added

- Added `CHANGELOG.md` to separate release-style repository changes from the session-oriented `DEVLOG.md`.
- Expanded the human-facing documentation for `dataviz-critique` with usage examples, input expectations, output contract, redesign alternative types, and how it differs from the other visualization skills.

### Changed

- Extended `dataviz-critique` from a critique-only skill into a critique-plus-redesign skill: after diagnosing a visual, it now proposes two or three better visualization alternatives when useful.
- Updated the Codex and Claude versions of `dataviz-critique` so alternatives are not random chart suggestions; each option must have a distinct analytical purpose, audience use, or intervention level.

## 2026-06-24

### Added

- Added `dataviz-critique` as a fourth public skill, with Codex and Claude skill files.
- Added `dataviz-critique/README.md` and `docs/skills/dataviz-critique.md`.
- Added `karthik-powerpoint-style` as a public presentation-slide skill.

### Changed

- Updated the root README and docs index to explain the four-skill structure.
- Fixed YAML quoting in `karthik-powerpoint-style` frontmatter so repository validation passes cleanly.

## 2026-06-19

### Added

- Added `dataviz-selector`, a chart-selection skill for choosing visualization forms from a dataset plus analytical question, hypothesis, or story.
- Added multi-skill sync/validation support through `sync-skills.py` and `sync.sh`.
- Added initial repository documentation and public skill docs.
