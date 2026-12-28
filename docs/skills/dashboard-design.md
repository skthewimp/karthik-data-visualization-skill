# Dashboard Design

Use `dashboard-design` when several numbers or charts are going on one page. It decides whether that should be a dashboard at all, who it is for, what goes on it and what to leave out. The chart skills take over for each chart.

## Use it

```text
What should go on this sales dashboard?
Is this dashboard any use to the CEO?
Review this dashboard. Is it a data puke?
```

## What it does

A dashboard is a reporting tool. It shows the same things in the same format so that somebody can see at a glance what is happening. The skill first asks whether that is what the reader needs. Numbers that change while you watch deserve a live dashboard. Numbers that change once a day or a week can be a dated report. Someone who wants to be told what to do needs a briefing, and someone asking why needs an analysis.

After that it is mostly about restraint: one kind of reader for each page, few filters, no cuts added just because they explained last month's problem, and old dashboards shut down. Every number has something to be read against, and the unusual ones stand out.

At the end it opens the real page on the device the reader will use, and checks that five seconds is enough.

## Where it came from

Karthik's own writing, mainly [Periodicals and Dashboards](https://www.noenthuda.com/2019/07/01/periodicals-and-dashboards/) (2019), [Decisions using dashboards](https://artofdatascience.substack.com/p/decisions-using-dashboards-part-one), [Dashboard Sprawl](https://artofdatascience.substack.com/p/dashboard-sprawl) and [Dashboards are fundamentally backward-looking tools](https://artofdatascience.substack.com/p/dashboards-are-fundamentally-backward) (2024), and [Dashboards will get leapfrogged](https://artofdatascience.substack.com/p/dashboards-will-get-leapfrogged) (2026). The term "data puke" is from Avinash Kaushik's [2014 post](https://www.kaushik.net/avinash/digital-dashboards-strategic-tactical-best-practices-tips-examples/). He wants insights, actions and business impact on the dashboard itself. Here those go in the briefing.

## Related skills

This skill stops at the page. It has nothing to say about how a single chart is drawn. `dataviz-selector` chooses a chart's form and `karthik-data-visualization` styles it. `dataviz-critique` and `dataviz-eval` judge single charts. `data-story` is for a published piece with one argument.
