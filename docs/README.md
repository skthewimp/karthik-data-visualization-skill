# Documentation

Human-facing documentation for the public data visualization skills. Start here when you want to understand the repo without reading every `SKILL.md`.

## Skill docs

- [`skills/dataviz-selector.md`](skills/dataviz-selector.md) - how to use the chart-selection skill
- [`skills/dashboard-design.md`](skills/dashboard-design.md) - how to plan or review a dashboard so it isn't a data puke
- [`skills/karthik-data-visualization.md`](skills/karthik-data-visualization.md) - how to use the chart-styling skill
- [`skills/karthik-powerpoint-style.md`](skills/karthik-powerpoint-style.md) - how to use the presentation-slide style skill
- [`skills/dataviz-critique.md`](skills/dataviz-critique.md) - how to critique and redesign existing visuals
- [`skills/dataviz-fix.md`](skills/dataviz-fix.md) - how to repair a chart through a feedback loop and learn only reusable lessons
- [`skills/dataviz-orchestrator.md`](skills/dataviz-orchestrator.md) - how to go from a dataset and loose question to a finished visual story
- [`skills/dataviz-eval.md`](skills/dataviz-eval.md) - send/revise verdicts on a rendered chart
- [`skills/karthik-analysis-planner.md`](skills/karthik-analysis-planner.md) - how to turn fuzzy data questions into analysis contracts
- [`skills/dataset-question-generator.md`](skills/dataset-question-generator.md) - how to generate fresh visualisable questions from raw datasets
- [`skills/karthik-data-cleaning.md`](skills/karthik-data-cleaning.md) - how to clean tabular data in context before analysis or charting
- [`skills/chart-annotations.md`](skills/chart-annotations.md) - how to decide what a chart marks and what the label says
- [`skills/chart-explainer.md`](skills/chart-explainer.md) - how to write the two-line note that accompanies a chart or table
- [`skills/exploratory-notebook.md`](skills/exploratory-notebook.md) - how to explore a dataset by following questions
- [`skills/data-story.md`](skills/data-story.md) - how to analyse data for a published story
- [`skills/machine-learning.md`](skills/machine-learning.md) - how to build, improve or choose a model by reading the cases it gets wrong
- [`skills/karthik-r-analysis-style.md`](skills/karthik-r-analysis-style.md) - how to write an exploratory R scratchpad or notebook
- [`skills/karthik-r-code-style.md`](skills/karthik-r-code-style.md) - how R code is laid out: pipes, brackets, assignment, indentation
- [`skills/dataviz-color.md`](skills/dataviz-color.md) - how to choose and assign colours for one chart
- [`skills/dataviz-precision.md`](skills/dataviz-precision.md) - how many digits to show, keyed to the spread
- [`skills/karthik-table-style.md`](skills/karthik-table-style.md) - how to format a table as a visualization

## Project notes

- [`what-not-to-do.md`](what-not-to-do.md) - how the skills and the repair site got worse in Aug-Sep 2026, and the changes not to make again
- [`mcp.md`](mcp.md) - the boundary between skill judgement and deterministic rendering/inspection capabilities
- [`../CHANGELOG.md`](../CHANGELOG.md) - release-style summary of public repo changes
- [`../DEVLOG.md`](../DEVLOG.md) - session devlog with prompts and work done
- [`blog/`](blog/) - longer project writeups

## Development workflow

1. Edit skills in `<skill>/codex/SKILL.md` and `<skill>/claude/SKILL.md`.
2. Keep human documentation in `docs/`.
3. Run `./sync.sh --no-pull --validate-only` to check skill metadata.
4. Run `./sync.sh --no-pull` to install local copies.
5. Commit source and docs only; do not commit generated distributions.

Keep README files in public folders. They are part of the repo navigation contract for newcomers.
