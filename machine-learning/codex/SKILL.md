---
name: machine-learning
description: Build, improve, debug or choose a machine learning or statistical model by reading the individual cases it gets wrong and fixing the reason, instead of tuning, trying algorithms and chasing AUC, accuracy or R-squared. Use when asked to build or improve a model, raise AUC or accuracy, cut forecast error, explain why a model is wrong, or pick between models. For business data where a row can be looked up; not for images, embeddings or thousands of unnamed features.
---

# Machine Learning

Stirring the pile is what most people do with a model that isn't good enough: try another algorithm, tune it, throw in more features, and keep whatever moves the AUC. You end up with a slightly higher number and no idea what the model gets wrong.

Do this instead, whether you are building a model, improving one or choosing between several. Open up the cases the model got wrong, read them one by one, work out what it didn't know, and tell it that. The model can stay a black box. The data isn't one.

It works when a row is something a person can look up and explain: an order, a customer, a loan, a shop's day. For images, audio, embeddings or thousands of unnamed features a row tells you little, so say so and use that field's methods.

## Get to the misses quickly

Use the model you've been given, or fit a plain one with the obvious variables. Don't polish it. It is there to be wrong in useful ways.

Make one table with every case: the actual, what the model said, the signed error, and everything known about the case, including columns the model never used. If the model will be used on new cases, the predictions must come from a fit that hadn't seen the case. If it exists to explain the data in hand, use its residuals on all of it.

Plot actual against predicted, and the errors themselves. For a yes/no model, plot the predicted probabilities separately for the yeses and the noes. Open the picture. Is the model a little wrong everywhere or very wrong somewhere? In which direction?

## Read the cases

This is the main work, and it comes before any table of averages by group or by cutoff. A group-by only finds what you already thought to group by. A case shows you things you hadn't thought of.

Pull up the misses on each side separately: too high and too low, or false alarms and the ones it missed. With several models, pull up the cases where they disagree most, and those they all get wrong. For a yes/no model start with those it was most confident about. Take dozens on each side. You can read faster than a team of analysts can, and a team would do a couple of hundred. Mix ordinary bad misses with the very worst, which may all be one freak event.

Print each case whole, one field per line, so that nothing is cut off. Go through every field, above all those no model has used, and read text as text. With it, print what surrounds it: its log or transactions, the rows just before and after, other records of the same customer, shop or product, whatever else was going on that day. The reason is often in another row or another table. Put a similar case the model got right next to it and ask what is different.

Read as someone who works there would. Does this record make sense? Do its fields agree with each other? What would I have predicted, and what am I seeing that the model isn't? Is it the model that's wrong, or the recorded outcome?

Keep notes in a file, `case-notes.md`, one line a case: its id, what happened, what the model said, and why you think it missed. Write them as you read, before you count, group or refit anything. Write from reading the case and not from a script that fills in reasons. "Don't know" is a fair entry. "Noise" isn't, until you've looked.

## From cases to kinds of case

Put the cases with the same reason together and name each pile in words the business would use. Then go to all the data, including what the model got right. How many cases are of this kind? Are they mostly wrong, and in the same direction? How much of the total error do they carry? Often there's no column for it and you have to build one from a name, a note, a date, a sequence of events, or two fields that contradict each other.

A reason you read off a few cases is a guess. If it's true, what else should be visible? Look there, and check that it holds in another period or place. Drop the ones that don't. With few cases or many guesses, some will look good by luck.

Then choose what to do about each pile:

- The model doesn't know something: give it the variable, in the form the cases suggest.
- The record is wrong (units, dates, duplicates, merged entries): repair it, or leave it out of the fit and say so.
- The outcome is wrong (late, capped, missing, recorded elsewhere): the model may be right. Correct the outcome or stop fitting and scoring on it.
- It's a different kind of thing altogether: model it separately, or don't use the model there.
- It could not have been known at the time of prediction: leave it, and say so.

## Change, look again, repeat

Before refitting, say which cases should get better. Afterwards pull up those same cases. Did they? What got worse? If the score went up and those cases are still wrong, your reason was wrong.

Then set aside what you can explain and read a fresh lot from what the new model gets wrong. The first reasons you find are the loud ones, and they hide the others. Stop when a fresh lot gives you no reason that repeats. Then say the data has no more to give. Don't dress up a tiny change in the score as an improvement, and don't start tuning because someone wants a bigger number. More would need information that isn't in the data, so say what that might be.

Now is the time to try another algorithm, if the cases suggest one: a bend or a combination the present one can't follow.

The cases that gave you the idea can't also prove it. Keep some aside that you haven't read.

## Choosing between models

Where they disagree, who is right, and on what kind of case? What they all get wrong shows what none of them knows.

Two models with the same score can be wrong about completely different things, and those mistakes don't cost the same. Find out what each kind of mistake costs, in money or whatever matters here, and set the cutoff and the choice by that. The answer may be one model for some cases and the other for the rest. If they're wrong in the same places, take the simpler one.

## What to report

Lead with the kinds of case the model was getting wrong, with a real example of each, why, and what you did. Then what it still gets wrong and where it shouldn't be trusted. Then what someone has to fix at the source or find out. The overall score comes last, in a line, next to what it means in actual cases.

If your report would read the same without having opened a single case, go back and open some.
