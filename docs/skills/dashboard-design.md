# Dashboard Design

Use `dashboard-design` once you know you want a dashboard. It covers what goes on the page, how it is arranged and what stands out. The chart skills take over for each chart.

## Use it

```text
Design a dashboard for these 20 sales metrics.
Should this dashboard keep its map?
This dashboard is dull. What should lead it? Our brand guide is attached.
Different teams use this dashboard for different things. Rearrange it.
Review this dashboard. Is it a data puke?
```

## What it does

People come to the same dashboard for different things, so everything they need has to be there. A report can show five metrics out of twenty. If a dashboard does that, somebody else's metric has gone missing.

So the skill starts by listing every metric, breakdown and time period the page has to hold, and checks the finished page against that list. In between it is mostly arrangement: group by subject, show similar metrics the same way, keep things in the same place, and don't hide numbers behind dropdowns when they can be shown together. Every number has something to be read against, and the unusual ones stand out. Rows of numbers get conditional formatting: bars for amounts, shades for rates and changes, and one meaning for each colour across the page.

One thing leads the page, large, in a form that suits the subject. The full set follows at a clearly smaller size. Longer pages can have a smaller lead in each section. The lead stays the same from day to day, and only its headline changes. If there is a brand or style guide, its colours and fonts win over the skill's defaults.

Places go in a table unless location itself matters. The test is to imagine the values shuffled among the places. If the map would be no less useful, it wasn't showing anything geographical.

A public dashboard gets a few more things: the full data as a clean file, a way to look up your own city or topic, and a link for every view.

At the end it opens the real page and looks for what a few different readers would each have come for.

## Where it came from

Karthik's direction that a dashboard has to carry everything its different users need, and his writing, mainly [Periodicals and Dashboards](https://www.noenthuda.com/2019/07/01/periodicals-and-dashboards/) (2019), [Decisions using dashboards](https://artofdatascience.substack.com/p/decisions-using-dashboards-part-one), [Dashboard Sprawl](https://artofdatascience.substack.com/p/dashboard-sprawl) and [Dashboards are fundamentally backward-looking tools](https://artofdatascience.substack.com/p/dashboards-are-fundamentally-backward) (2024), and [Dashboards will get leapfrogged](https://artofdatascience.substack.com/p/dashboards-will-get-leapfrogged) (2026). The term "data puke" is from Avinash Kaushik's [2014 post](https://www.kaushik.net/avinash/digital-dashboards-strategic-tactical-best-practices-tips-examples/). He wants fewer metrics, with insights, actions and business impact on the dashboard itself. This skill keeps all the metrics, and only reports.

The part on public dashboards is from Aman Bhargava's VizChitra 2026 talk, [Dashboards of our Discontent](https://www.youtube.com/watch?v=Wv07zvMvHFk).

## Related skills

This skill stops at the page. It has nothing to say about how a single chart is drawn. `dataviz-selector` chooses a chart's form and `karthik-data-visualization` styles it. `dataviz-critique` and `dataviz-eval` judge single charts. `data-story` is for a published piece with one argument.
