---
name: exploratory-notebook
description: Explore a dataset by following questions rather than profiling it - ask, convert to a data question, run one probe, look at the output, and let it raise the next question, to whatever depth is interesting. Use when asked to "explore this data", do EDA, find what's interesting in a dataset, dig into data, or build or extend an exploratory notebook. Use instead of row counts, missing-value audits and per-column summaries.
---

# Exploratory Notebook

Use when someone hands over data and says "explore this", "what's in here", "build an exploratory notebook", or wants to keep digging in one. The goal is to understand whatever the data is about - the election, the shops, the commuters. Describing the file (rows, columns, missing values, a histogram per column) is not exploration.

Own which question comes next. Notebook texture and R idiom belong to `karthik-r-analysis-style`, the note under a plot to `chart-explainer`, substantive cleaning to `karthik-data-cleaning`. Don't open with a ranked question list or an analysis contract: here questions come out of the output.

## The loop

1. **Ask** something about the world, in plain words. "Did the opposition uniting cost them seats?"
2. **Convert** it into a data question: which rows, what measure, compared with what. "Effective number of parties per seat, this election against the last."
3. **Run one probe** - one chunk, one table or plot.
4. **Look at the output.** Read the printed numbers. Open the plot as an image.
5. **React**, in a line or two under the chunk: what it says, and whether that is what you expected.
6. **Choose the next question from that reaction.** Go to 1.

Never write chunk N+1 before seeing the output of chunk N. Drafting a whole notebook and then running it is the failure this skill exists to prevent: the questions were all picked before anything was learnt, so they can only be generic. Don't batch probes into one script to save time either.

## How to run it

- Work in the project's language and notebook format; `.Rmd` with `output: html_notebook` if there is nothing to go by. Put the notebook where the user will find it, beside the data or in the project.
- Run each probe as you add it, and keep state between probes so a big load or join happens once: a live session or kernel if there is one, otherwise save the working objects to a temporary file and reload them at the start of the next run. Save each plot to a temporary PNG and view it.
- Append the question, the chunk and the reaction to the notebook after each probe. Keep run-time scaffolding (reloading state, saving PNGs) out of the notebook, and never knit or render it.
- Carry on through as many probes as the data deserves without stopping for approval. When the user comes back with a hunch, that becomes the next question.

## Where to start

Print the data to learn what a row is and what the columns mean. That's for you; it earns no section in the notebook.

Then take whichever of these is strongest:

- **What the user is curious about**, if they've said.
- **The first thing anyone who knows this subject would ask.** Who won? Are sales growing? When are the trains full? One aggregate in the domain's own measure.
- **Something people believe about this subject** that this data could confirm or kill.

State what you expect before looking, at least to yourself. An output can only surprise you if you had a guess, and surprise is what steers everything after this.

Bring in what you know about the subject: the measures its practitioners use, the events in the period, the arguments people have about it. Choosing *what* to analyse is nearly all of the work, and column names alone won't tell you.

## From reaction to next question

Having looked, ask what this output makes you want to know. Typical turns:

| What you saw | Where it leads |
|---|---|
| A number that contradicts what you know | Go to the raw rows. It's a data problem or a finding; find out which before building on it |
| Something big or odd | Is it new, or was it always so? Compare with last time, other places, everyone else |
| A pattern with a boring explanation - mix, size, one giant customer, an old regime | Remove that explanation and look again. Does it survive? |
| A total that moved | Who moved it, and where? More of them, or more from each? |
| A difference that could just be exposure | Change the denominator, and again if that one is unfair too |
| An average you don't trust | Look at the distribution, then at the rows in the tail |
| An entity that stands out, or noticed in passing in a table about something else | Follow that one. Put it beside its nearest comparable |
| A relationship | Where does it break? Who are the exceptions, and what do they share? |
| A result that feels fragile | How much would have to change to overturn it? |
| A plot you can't read, or a method that gives mush | Drop it. Try something cruder, or a different grain |
| Nothing | Say so. If someone would have bet otherwise, that null is a finding |

These show the kind of thinking; they aren't a list to work through. The right next question is often specific to the subject and in no table.

Building a new object is often the turn that opens things up: the interesting unit (a journey, a customer's first month, a straight fight) is rarely the row you were given.

## The tree

Questions branch. One output may raise three; pursue the most interesting, all the way down, and note the others in a line so they aren't lost. Depth first.

- **Go deeper** while each answer changes what you think or raises a sharper question.
- **Back out** when the answer is settled, dull, or beyond the data. Say "dead end", go back to the last open branch, and take that.
- **Jump** when something unrelated occurs to you. A new branch off the root is fine.
- **Come back to the top** when a thread runs out, as below. Running out of one thread is not the end.
- **Stop** when you've come back to the top and nothing there is worth another thread.

Expect it to be lopsided: one thread nine probes deep, another four, two abandoned after one. Equal treatment of every variable means nothing was being followed.

Looking at many cuts throws up flukes. Before leaning on a surprise, check that it has enough observations and shows up in another period, group or measure.

### Coming back to the top

A good thread makes you forget the rest of the data. When one runs out, look up and ask two things:

- **What did I leave open?** Every aside and "not followed" is a question you've already found interesting. Run it, unless the data can't answer it.
- **What haven't I touched?** Look at the columns, people, places and periods no probe has used. What would someone who knows the subject want from them, and could any of them overturn or explain what I've found? Ask that as a proper question, with a guess, and follow it if the answer surprises. An untouched column with no question behind it stays untouched: a summary of each one is the column tour again.

Do this after every long thread. The best finding is often in the second or third one.

## Data quality

Meet it when it bites. Before building on a column for the first time, check it against another column that limits what it can be - parts add up to the total, a delivery comes after its order. Its own distribution won't tell you: wrong values can look perfectly ordinary until you see whose they are. Check before filtering, since the filter that tidies the chart also throws out the evidence. It's one line, and it belongs in the notebook only if it fails. If a result looks wrong, trace it, fix it there, say what was wrong, and rerun what it affected. Missing values matter when the missingness changes an answer or tells you something about the subject ("no ratings after March - did they stop asking?"). Otherwise leave them out.

A check with something at stake belongs: does the total match the published figure? Are all 543 seats there? Tie it to a fact about the world.

## What this looks like

A real thread, from an election results file:

> Who won how many seats? → *239. I thought it was 240.* → Why? One winner has no votes recorded → *it was uncontested; max() dropped it.* Fix. → How close were the contests? Sort by margin → *"None of the above" came second in one seat, with 2 lakh votes!* → Is NOTA big everywhere? *12,000 a seat, steep.* → Is that new? Last election → *about the same. So no, and I'd assumed it was.* → Dead end. Go up. → How many were straight fights? *327 of 543.* → They say the opposition uniting is what did it. More straight fights than last time? → *No, marginally fewer. That narrative is wrong.* → Then which seats flipped? ...

Nobody could have planned that list. The missing value turned up because the seat count was off by one, and the NOTA branch because someone was reading a table about margins.

## Before handing over

- **Could this have been written without running anything?** If the sequence of questions would be the same whatever the outputs said, it isn't an exploration. Go back to the first output and react to it.
- **Would any section survive unchanged on a different dataset?** Cut it.
- **Can each probe name what prompted it** - an earlier output, or a fact or belief about the subject?
- **Is there a list of things not followed?** If this data can answer any of them, you aren't done.
- **Are the dead ends still there?** Leave them, and leave the order alone.

In the reply, tell the user what you now understand that you didn't before, what surprised you, what turned out to be nothing, and what would need data you don't have. Not the row count.
