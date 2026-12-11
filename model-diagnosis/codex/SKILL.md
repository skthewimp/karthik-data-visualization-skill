---
name: model-diagnosis
description: Choose between competing business models (demand, sales, pricing, credit, customers, operations), or improve an existing one, by looking at the distribution of errors - where each model does well and badly, which cases they disagree on, and what that says about what is missing - instead of comparing average metrics. Use for model comparison or selection, residual and error analysis, "which model is better", "why is this model wrong", or "how do I improve this model", for explanatory and predictive models alike. Not for scientific or high-dimensional models.
---

# Model Diagnosis

Use when there are two or more models to choose from, or one that needs to get better. An average score says how much a model is wrong. It doesn't say where, in which direction or why, and those are what you need both to choose and to improve.

This is for business models and others like them: sales, demand, pricing, credit, customers, operations. A row is something you can name and look up, the fields mean something, and someone who knows the business can say why a case went wrong. It is not for scientific or high-dimensional models, such as images, genomics, text embeddings or thousands of anonymous features. There a single row tells you little. Say so and use that field's own methods.

Own the reading of errors and what to do about them. `exploratory-notebook` covers open-ended probing of a dataset, and chart skills cover how the pictures look.

## Put the errors next to the data

Build one table with a row per case: the actual, what each model said, the signed error of each, and everything else known about the case, including fields no model used. Every model must be judged on the same cases. Keep the sign, because over and under usually have different causes. Express the error in the terms that matter for the subject: a ratio when a 2x miss is equally bad for small and large cases, the original units when each unit costs the same. For a yes/no outcome a single row's error says little, so group cases and compare what was predicted with what happened.

If the model exists to explain the data in hand, its residuals on all of that data are the material. If it will be used on cases it hasn't seen, use its errors on cases it wasn't fitted to.

Don't compute a leaderboard first. Once you've seen that one model is 3% better, everything after that becomes an explanation of the 3%.

## Look

Take one look at a time. Make a picture, open it, say what it shows, and let that decide the next one.

Start with actual against predicted, and the distribution of the signed error for each model. Is it a little wrong everywhere or very wrong somewhere? Lopsided? Two humps?

Then pull up individual cases the model got wrong, before cutting anything by group. This is the main work. Take a bunch, too high and too low separately, because the two sides usually go wrong for different reasons. Include ordinary bad misses along with the very worst, which can all be the same freak event.

Read each one whole, as someone in the business would: its name and every field, its raw records, what came before and after, and a similar case that went fine. Write a line on what happened, what the model said and why it got that wrong. Use what you know about that shop, product, city or date too, since the reason is often something in the world that isn't in the file. Mark it as a guess unless the data shows it. "One-off" and "noise" aren't reasons until you have looked, and "don't know" is a fair entry.

Then generalise. Put cases with the same reason together and say what kind of case each pile is, in words the business would use. That kind may not be a column in the data yet: it may be in a name, a date, or a combination of fields, so build the column. Now go back to all the cases, including those the model got right. How many are of this kind, are they mostly wrong in the same direction, and how much of the total error do they carry? That tells you which pile to fix first.

Don't settle for the first good reason. Try it on each case in its pile, and on what came before and after: if it were true, what should the neighbouring cases look like? Take out the ones it doesn't fit. Then set aside everything you can explain, pull up a fresh bunch from what is still wrong, and read those the same way. Stop when a fresh bunch gives no reason that repeats.

Now ask where else the errors live. Choose the cuts an insider would suspect: time, size, place, type, how much data the model had to go on. A table of average error by group is the same mistake one level down, so show the individual errors within each group, or their spread. Plot against continuous fields as they are, since a bend or a step is lost once you bin. Go down a level when a group looks fine, because opposite errors inside it cancel.

With competing models, the cases that matter are the ones where they disagree. Plot one model's error against the other's. Where does each win, by how much, and what do those cases have in common? Cases that every model gets wrong point at something none of them knows.

## Work out why

A pattern in the errors is a clue to what the model doesn't know. Look at its shape:

| What you see | What it may mean |
|---|---|
| Errors bend along a predictor | Wrong shape for that relationship |
| One group is off in one direction | Something about the group is missing, or it is really a different population |
| Errors lean one way for a stretch of time, or repeat with the calendar | A regime changed, or a cycle is missing |
| Every case is off by about the same amount | The level is wrong; the structure may be fine |
| Large actuals under-predicted and small ones over | Check against predicted values first, since any noisy outcome looks like this when sorted by the actual |
| Wide errors where there is little data | Noise. Borrow strength from similar cases |
| A few enormous misses | Bad record, one-off event, or a kind of case the model was never meant for |
| A model built from parts is off | Compare each part with its own actual and find which one broke |

Suspect the actuals too. A recorded outcome can be capped, late, missing or measured differently in some places, and a model that looks wrong there may be right.

Then try to prove yourself wrong. If the explanation is true, what else should be visible? Look there. Some group will always look bad if you cut often enough, so count your cuts and the cases behind the pattern, and check whether it repeats in other periods, places or comparable groups. A pattern with no reason behind it that doesn't repeat is noise. When nothing is left but noise, say that the model has got what this data can give and stop.

## Improve

Make the change the explanation calls for, and only that: the missing variable, a different shape, separate models for separate populations, a corrected record, pooling for thin groups. Prefer fixing the cause to bolting on a correction for the symptom. Blending two models is a correction too: it can help, but it doesn't tell you why either is wrong. A fancier algorithm or more tuning, without knowing what is wrong, is guessing.

Say beforehand which errors should shrink. Refit, and plot old and new errors together on the same cases. Did those shrink? What got worse? If the average improved but the pattern you were fixing is still there, the explanation was wrong, even though the score went up. Then look at the new errors, which will show the next thing.

If the fix is meant to work on new cases, the cases that suggested it can't also be the proof. Check it on others.

## Choose

Decide by what the mistakes cost in use. Which cases matter most, which direction hurts more, and is a rare huge miss worse than many small ones? Then say where each model can be trusted.

The answer may be one model everywhere, different models for different cases, a new model that takes what each one knows, or none for some cases. If two models are wrong in the same places by the same amounts, the choice doesn't matter: take the simpler one and spend the effort on what both are missing.

Averages come in at the end, to check how much the thing you found matters overall. If the average disagrees with what you saw, find the cases responsible.

## Before handing over

- Could the recommendation have been written from the score table alone? Then you haven't looked yet.
- Did you open the plots? Did you read individual misses on each side, and can you name them with the right direction and a reason or a "don't know"? Put the telling ones in the answer, under the kind of case they stand for.
- Does each proposed improvement follow from a pattern you can show, with a reason, that held up somewhere else?
- Say what you checked that turned out to be nothing, and where the chosen model still shouldn't be trusted.

Lead with where each model works and fails and why, then the choice, then what to change. Show the picture that carries it.
