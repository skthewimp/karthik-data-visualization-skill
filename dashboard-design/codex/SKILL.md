---
name: dashboard-design
description: Plan, build, extend or review a dashboard, KPI page, scorecard, monitoring screen or recurring report. Use when deciding whether something should be a dashboard at all, who it is for, what goes on it and what to leave out, or whether an existing dashboard is useful. Not for styling a single chart.
---

# Dashboard Design

Use when planning, building, extending or reviewing a page that shows several numbers or charts together.

A dashboard reports. It shows the same few things in the same format, again and again, so that someone who knows the business can see at a glance what is happening. It isn't an analysis tool. Most bad dashboards come from asking one to be both, or from making one page serve everybody. What results is a data puke (Avinash Kaushik's term): plenty of numbers, and the reader has to find what matters.

This skill is about the page: whether it should exist, who it is for, what goes on it, how it is arranged and what it draws attention to. It doesn't decide how any single chart looks. `dataviz-selector` chooses each chart's form, `karthik-data-visualization` styles it, `dataviz-critique` reviews it, and `karthik-table-style` handles tables.

## Check that it should be a dashboard

Name the reader, what they do with the numbers, and how often those numbers change. Then choose:

| The reader needs to | Make |
|---|---|
| Watch something as it happens, and step in | A live dashboard |
| Follow the same numbers every day, week or month | A dated report, sent at that frequency and kept. Each edition adds to the last one instead of overwriting it |
| Be told what happened and what to do about it | A briefing: an analyst's findings in words, with the charts that support them |
| Find out why, or ask questions of their own | An analysis, or an explorer for someone with the time and context to use it |

The same page can't do all four. Senior people mostly want the briefing, and giving them an explorer leaves them with the analyst's job. If what was asked for is the wrong one of these, say so before building.

## Make it for one kind of reader

- Give different readers different pages, built on the same metric definitions so that their numbers agree.
- Every filter, tab and dropdown is work handed to the reader. If someone always picks the same setting, build the page with that setting. Interactivity belongs in an explorer.
- Put it where they already look: email, chat, a shared sheet, a phone. A login or a slow load can be enough to stop people using it.

## Keep it small

- Start from what the reader has to keep track of, not from the fields available. If nobody would act differently when a number changed, leave it out.
- Put the most important thing first and make it the biggest. A grid of equal boxes leaves the choosing to the reader.
- Keep everything in the same place and format from one day or edition to the next, so that a regular reader knows where to look.
- Don't add a cut because it explained the last problem. The next problem may have another cause, and the cut will stay for ever. Do that analysis separately.
- Drop what has stopped being useful, and shut down dashboards that have been replaced.

## Say what is happening

- Give each number something to be read against: a target, an earlier period, its usual range.
- Make the unusual stand out, and don't draw attention to ordinary movement. A page that looks the same every day hides the day that is different. "Nothing unusual" is a useful thing to report.
- Show how recent the data is, and make late or missing data obvious.
- A breakdown shows where a number moved. It doesn't show why. Give a reason only when someone has looked into it, and mark a guess as a guess.
- Recommendations belong in a briefing, or beside an alert whose response is already agreed. Don't generate advice or an estimate of impact to fill a space.

## Look at it as the reader

Open the real page on the device they will use. Look for five seconds, then say what is happening and whether anything is unusual. If you can't, or had to click to find out, fix that first. Then take out whatever you didn't use.

When reviewing, say what kind of page it is and what kind its reader needs. List the problems with the misleading ones first, and say what already works. Leave faults inside a single chart to the chart skills, unless they mislead about the page as a whole.
