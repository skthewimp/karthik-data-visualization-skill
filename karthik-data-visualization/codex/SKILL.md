---
name: karthik-data-visualization
description: Create or review charts, dashboards, and data visualizations in Karthik's style. Use for plots, labels, palettes, annotations, and visual analysis.
---

# Karthik Data Visualization

Use this skill for any chart, graph, dashboard, or data visualization work, including chart-generating code, visual analysis pages, annotations, captions, labels, palettes, and chart review.

Apply the workflow below before finalizing design decisions or chart code. Private local references may add nuance, but this public skill is self-contained.

Workflow:

**Semantic preflight:** before selecting a form, identify the measure's dimensional meaning, the displayed universe and denominator, the relevant time/context boundaries, the strength of any claim, and whether the units are interpretable for the audience. Make these semantics unmistakable through the most appropriate combination of wording, scale, labels, annotations, chart form, and context. A chart that is numerically faithful but invites a materially different interpretation is not repaired.

1. Clarify the analytical job: what comparison matters, what the viewer should learn, and what evidence supports it. Separate what is directly supported by the supplied data from what is only inferred from a screenshot.
2. Choose the structure: line/point for time, range plot for intervals, small multiples for category comparison, table/sparkline for dense metric scans, bar/table for part-to-whole, or a directly labelled pie/treemap when there are only two or three parts or a long tail of minor ones. Do not invent a more detailed structure than the evidence supports.
3. Build from data outward: data first, direct labels second, annotations third, grids/axes last.
4. Check graphical integrity: scales, baselines, proportional encoding, missing context, and any visual effect that exaggerates or understates the data effect.
5. Apply the eraser test: remove any ink that does not carry data, labels, or necessary context.
6. Render and inspect the exported image; if anything is clipped, overlapping, or misaligned, adjust labels, spacing, hierarchy, and source notes from the actual output, then render again.

Core operating rules:

- Follow low-chartjunk, high data-ink, direct-labeling principles. Empty space is waste too: if a form leaves most of the canvas blank (a long tail of near-zero bars) or cuts ink until text is too small or faint to read, change the form or shrink the canvas.
- Use white backgrounds by default; use another background only when it improves contrast, grouping, or an established project system.
- Use a clean proportional sans typeface (the project or brand face if one exists). Monospace or a dark canvas only when explicitly asked.
- Title the chart with its finding, and keep the subject and scope in it: what is measured, for whom, where, when. Fall back to a question or a plain measure when the evidence will not support a claim; never manufacture one.
- Prefer static PNG/SVG exports unless interactivity is explicitly needed.
- Choose the identification system from the chart's density and geometry. Prefer direct labels when every important mark or series can be named legibly and unambiguously at delivery size; otherwise use a categorical axis, legend, grouping, or small multiples.
- Give each category or series one primary identification route. When a direct label carries the identity that a categorical axis or legend would carry, remove that redundant axis or legend. Keep quantitative scales, baselines, and references only when they add information the direct labels do not.
- When one removed legend served several panels, replace its lookup in every panel that uses the mapping unless an equally immediate shared labelling system makes each panel independently interpretable. Do not direct-label only the easiest panel. Enumerate the expected labels per panel before rendering.
- Use perceptual proximity to bind labels to marks. The intended label-mark relationship must be visually stronger than competing relationships with nearby labels or marks. Judge distance to the visible target, not merely to a shared row, plot edge, or baseline; alignment alone does not bridge unstructured whitespace. Use adjacency or a restrained guide. When end labels crowd, nudge them apart and tie each to its mark with a short leader line. Switch to a legend, grouping or small multiples only when leader lines would still leave the pairing unclear.
- Preserve an existing semantic palette unless changing it solves a stated problem. When colour encodes a series, category, state, or direction, derive every mark, connector, direct label, annotation, and legend entry from the same mapping.
- Every encoded colour must remain perceptually distinct from the background and adjacent series at the intended display size and after compression. Replace, darken, outline, or add another channel when a light or low-contrast colour disappears.
- Use domain-specific palettes where meaningful; avoid decorative or arbitrary series colours and do not copy one chart family's colours blindly.
- Tune labels and spacing after rendering, not just from code inspection.
- Label only the marks that carry the reading: series identities, endpoints, the focal comparison, genuine exceptions, values the reader must look up. Points that only repeat a shape or level a labelled neighbour already shows stay unlabelled.
- Treat labels, values, marks, and annotations as relationship units. Place or connect them so the intended pairing is immediate at delivery size; mere row alignment is insufficient when large gaps or competing alignments make the association uncertain.
- Make whitespace do one of three jobs: group related elements, separate unrelated elements, or create emphasis. Inspect title-to-plot, label-to-mark, panel-to-panel, plot-to-note, and outer gaps independently; trim or restructure blank area that serves none of them.
- Check rendered text and mark bounds for collisions, clipping, and occlusion. Fix the layout, wrapping, placement, or form before reducing legible type.
- Favor visual forms that make comparison and change easy to read.
- Prefer line charts over stacked bars or areas when the question is trend comparison, including how shares change over time: one line per part, labelled at its end.
- Use stacked bars only for broad composition. Only segments that begin or end on an aligned baseline support precise visual comparison; fixed-total stacks align both outer edges, but internal segments still float. Direct labels support value lookup, not easy across-bar pattern comparison. If exact component comparison matters, switch to a form with aligned component baselines.
- Make visual hierarchy match information hierarchy: data, labels, annotations, grids, borders.
- Show comparison and context explicitly; a chart should answer "compared to what?"
- Use colour sparingly: muted for context, a strong colour for emphasis or true encoding. Neutral need not mean grey; one quiet colour for all equal-status marks is fine.
- Exactly one thing should pop first. Emphasis is not colour alone: draw the focal series on top and heavier, with context muted behind it. After rendering, check where the eye actually lands.
- Fit the value axis to the data, not to the unit's theoretical range: a percentage does not need 0-100 by default. Length encodings still keep their zero.
- Use a log axis when positive values on a position encoding span orders of magnitude.
- Mark each observation on a time-series line with a point, unless the series is too dense for points to stay distinct.
- Put two measures with different units in separate panels on a shared x-axis, never on a dual y-axis.
- When small-multiple panels differ greatly in size and each panel's shape is the message, give each its own scale.
- Drop axis titles the ticks already explain, such as "Year" under a year axis.
- Mark an event in a time series with a dotted vertical line and a two- or three-word label.
- Two or three short callouts that explain a peak, dip or turn are welcome on a finished chart. They say why; they don't restate what the marks show.
- Keep subtitles focused on the insight or comparison, not the mechanics of how the chart was made.
- Let complexity come from the data, not decoration.

## Colour system

Colour must earn its place. Position, length, ordering, direct labels, and annotation should carry the main comparison; colour should clarify identity, order, direction, or emphasis.

- Default to one colour for all marks when the question and insight do not establish a focal item; it need not be grey. When the story is about one item among several, it's a trade-off between crowding and too many panels. While the lines stay easy to follow and label in one panel (usually up to about five), keep them together with the focal one coloured and the rest muted; once they start to tangle, switch to small multiples with the focal item's panel first. Use a focal colour only when the focal item is named by the question, supported by the evidence, or explicitly requested. Never manufacture a highlight to make a chart look designed. Use several categorical hues only when several identities genuinely need equal status; when they cease to remain separable at delivery size, use grouping, direct labels, or small multiples instead of more hues.
- Match the scale to the data: qualitative hues for nominal categories, one perceptually ordered sequential scale for magnitude, and a diverging scale only around a meaningful midpoint. Do not use a rainbow scale or encode ordered values with arbitrary categories.
- Do not give a residual bucket (Other, Misc, remainder) the focal colour or the first slot, even when it is the largest.
- Keep the same meaning in the same colour across panels and revisions. Reserve the most saturated or warm colour for the focal series, exception, or warning; equal-status series should have comparable visual weight.
- For signed or directional change, define the comparison direction first, then derive every relevant mark, gap, label, and legend entry from that same sign. Follow an established audience or brief convention for hues; reinforce the direction with sign, position, wording, shape, or another non-colour channel.
- Use WCAG as a diagnostic, not a design substitute. Target at least 4.5:1 for normal chart text, 3:1 for large text, and 3:1 against the background for small or thin essential marks. Large fills may use direct labels or boundaries, but they must remain immediately distinguishable.
- Do not rely on hue alone. Pair colour with direct labels, position, shape, line style, or ordering when identity matters. Avoid red-versus-green as the only distinction; prefer colour-blind-safe starting palettes such as Okabe-Ito, ColorBrewer, or viridis when appropriate.
- Adjacent or stacked regions must differ in both hue and lightness where possible. Add a restrained boundary only when separation otherwise fails. Essential marks cannot disappear into their background; adjust luminance, boundary, or encoding when they do.
- Use `dataviz-color` to choose and assign the actual series colours, and `dataviz-precision` to choose how many digits each displayed number gets.
- Inspect the exact export at its delivery size, after chat compression, and in grayscale. Simulate common colour-vision deficiencies when tools are available. If the comparison disappears, revise the encoding rather than adding stronger decoration.

When writing or changing chart code:

- Preserve the renderer already used by the project. For a new Karthik-style static chart with no project precedent, prefer R/ggplot2 when it is available. This is an implementation preference, not permission to carry over `theme_gray()` or any other library default without examining the export.
- Treat rendering and inspection capabilities as mechanical infrastructure, not a style system. Do not translate a sound ggplot2 chart into Matplotlib only because one backend exposes richer metadata. If Matplotlib is the practical fallback, define typography, palette, grid, axes, labels, and spacing deliberately; default Matplotlib aesthetics fail this skill.
- Keep the visual design deliberate, not library-default.
- Check that text is legible and non-overlapping at the intended output size. Text placed over a mark is an inside label, not clear space: verify contrast and padding against the mark. Inspect the worst example in each repeated placement pattern because direction, sign, length, or panel side can change where the same labelling rule lands.
- After changing an axis label, legend, or colour, inspect that exact element in the export. Confirm every required category remains identifiable and correctly bound to its marks. A legend may contain only mappings that appear in the chart, and each key must match the plotted colour plus its relevant line, point, or fill form—not colour alone.
- Make the chart stand alone without caveats doing all the work.
- Verify every label's value and identity against the same transformed data that positioned its mark, including ordering, stacking, normalization, and panel assignment. Proximity does not prove the pairing is right.
- When a series moves from observed to projected, change the line style, not the series identity. Connect the last observed point to the first projected one, and leave genuine missing observations as breaks.
- Save public chart outputs with stable, descriptive filenames when the project expects exported artifacts.
- Prefer small multiples to crowded multi-series panels when comparison across groups is the task.
- Never put bars in side-by-side columns: no horizontal column facets of bars, and no second column of bars shifted to start at an offset. They are extremely hard to read, worst when some bars are very short. Keep every bar on one common zero: pair the bars within each row for two groups; for two measures, draw the main one and put the other as a number in the row label; otherwise stack the panels in a single column or split the chart. The preference for small multiples does not override this.
- Consider sparklines or compact tables when many series need shape plus current value.
- Consider range frames, rug marks, or labeled data points when axes or ticks can carry more information.
- Include enough source, scale, timeframe, and transformation notes for a stranger to evaluate the evidence. Metric definitions and the source go in a small footnote at the bottom of the chart.
