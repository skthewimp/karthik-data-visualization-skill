---
name: dashboard-design
description: Design, build, extend or review a dashboard, KPI page, scorecard or monitoring screen. Use when arranging many metrics on one page for users with different needs, so that everything is present, each user can find theirs, and the unusual stands out. Not for styling a single chart.
---

# Dashboard Design

Use when designing, building, extending or reviewing a page that shows several numbers or charts together.

Start from the decision to have a dashboard. Whether there should be one isn't this skill's question.

Many people use the same dashboard, and they come to it for different things. So everything they need has to be on it. A report or a presentation can pick the five metrics out of twenty that make its point. A dashboard can't, because the fifteen left out are what somebody else came for. The job is to arrange all twenty so that each reader quickly finds their own, and nobody misses what is unusual.

This skill is about the page: what is on it, how it is arranged and what it draws attention to. It doesn't decide how any single chart looks. `dataviz-selector` chooses each chart's form, `karthik-data-visualization` styles it, `dataviz-critique` reviews it, and `karthik-table-style` handles tables.

## List everything that has to be there

- Write down every metric, breakdown and time period that was asked for, or that the existing page has. The design has to hold all of them.
- Don't drop one because it looks minor, hasn't moved or spoils the layout. If something seems unnecessary, say so and let the owner decide.
- The same number shown in two places can become one, as long as nothing is lost.
- Find out who the different readers are and what each comes for. That decides the grouping, not what gets left out.
- Use one definition for each metric across the page, and label it as what it is.

## Arrange it so that people can find things

- Group metrics by subject, in the terms the readers use. Put things that are read together next to each other.
- Show similar metrics the same way: same layout, same time periods, same order. A reader who has understood one has then understood them all, and many more fit.
- Put what most readers want first, and give it more room. Everything else stays visible, only quieter.
- Take space from decoration, repeated legends and empty boxes before taking it from the metrics.
- Keep everything in the same place from one day to the next, so that a regular reader knows where to look.
- If it can't all fit legibly on one page, split it by subject. Keep every headline number on the first page, with the detail behind it.

## Keep it in view

A number behind a dropdown, tab or hover is missing for whoever doesn't click. Show the alternatives together where they fit: all the regions, or the day, week and year. Use a filter when the list is too long to show, such as every store or product. Then start it on a useful setting, say what is selected, and keep the overall numbers in view.

## Say what is happening

- Give each number something to be read against: a target, an earlier period, its usual range.
- Make the unusual stand out from everything else on the page, and don't draw attention to ordinary movement. With this many metrics, a line at the top naming the unusual ones helps. It adds to the full set and doesn't replace it.
- Rows of numbers are a table, so format them with `karthik-table-style`, and format them conditionally by default. The next section says how.
- Show how recent the data is, and make late or missing data obvious.
- A breakdown shows where a number moved. It doesn't show why. Give a reason only when someone has looked into it.
- A dashboard reports. Don't generate advice or an estimate of impact to fill a space.

## Format the numbers so that patterns show

Bars and shades let a reader see the highs, lows and patterns without reading every cell.

- Use bars for amounts and shades for rates and changes. Where bars won't fit, or a few large values would flatten them, shade the amounts too.
- Decide what each cell is compared with: zero for a change; a target, or the average of its own group, for a rate. Keep totals off the scale used for their parts.
- One colour means better and another means worse, everywhere on the page. Reverse the scale where lower is better. Where neither direction is good, as with traffic, use a neutral colour.
- Use continuous scales, not bands with arbitrary cut-offs. Leave missing values blank, so that they don't look like low ones.
- Shading shows the general pattern. Mark the few things that need attention in another way as well, such as a coloured name, or they get lost in it.
- Don't add shades to a number that already has its range or target drawn beside it.
- Say in a note what the colours mean and what they are measured against.

## Use a map only when location matters

Places are usually just categories. A table or a bar chart makes them easier to find and rank, shows several metrics together, and gives a small place as much room as a big one. That is the default, even when the data comes by state or city.

Keep a map when:

- neighbouring places behave alike, or a pattern crosses borders: a cluster, a spread, coast against inland;
- the reader acts on location: where the outage, the flood or the delivery van is, what is close to it, how to get there;
- the exact spot matters and a name wouldn't tell the reader where it is.

To test it, imagine the values shuffled among the places. If the map would be no less useful, it isn't showing anything geographical, so use a table. Someone asking for a map, or the page having one already, is a reason to run this test and not an answer to it.

| The reader wants to | Use |
|---|---|
| Find a place, rank places, or compare them on several metrics | A table with conditional formatting |
| Compare places on one metric | Sorted bars |
| See how places have changed | A small line for each place, or a slope chart |
| See whether two measures go together | A scatter plot, not two maps |
| See where something is concentrated or spreading | A map, with a table beside it for the values |

- When the map goes, the places stay. List all of them, grouped by region if that helps people find theirs. If there are too many, show the biggest, add up the rest, and offer a search.
- When the map stays, remember that large empty areas dominate it. Shade rates and not counts, and if population matters more than land, use equal tiles or circles sized by population. Show "no data" differently from "low".

## If it is for the public

A company dashboard has known users with known questions, and they can act on the answers. The public are strangers. You can't predict what they will ask, and usually all they can do with a number is take it further: look up their own city, write a story, build something. So the page is also a way into the data.

- Offer the full data behind the page as one clean file, with codes turned into words and columns explained. A download of only what is on the screen isn't enough.
- Let people look up their own case, whether a place, a person or a topic, by the words they would use. Here search and filters are part of the job. They come on top of what is already in view.
- Give every view and every item its own link, so that whoever receives it sees the same thing. Keep old links working.
- Lead people in with something they recognise. A national total means little until they can see their own place in it, or compare it with something.
- Say where the data came from, how each number was worked out and when it was last updated. Decide who will keep it running after the launch.

## Look at it as the readers

Open the real page on the devices they will use, and check that it loads quickly.

1. Go through the list of what had to be there, and find each item on the page.
2. Take a few different readers, and look for what each came for. If it takes more than a few seconds, fix the grouping or the order.
3. Look at the whole page for five seconds, and say what is unusual. If you can't, fix the emphasis.
4. For a public page, look up one case of your own, send yourself the link, and open the data file.

When reviewing, list the problems with the misleading ones first, and say what already works. Fix crowding by rearranging, not by recommending fewer metrics. Leave faults inside a single chart to the chart skills, unless they mislead about the page as a whole.
