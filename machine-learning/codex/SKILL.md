---
name: machine-learning
description: Build, improve, explain or choose a machine learning or statistical model - what is being estimated, how the observations arose, how variables are constructed and combined, why the model gives a particular answer, and which individual cases it gets wrong. Use when asked to build or improve a model, raise AUC, accuracy or R-squared, cut forecast error, interpret a model, or pick between models, whether descriptive or predictive. For data where a row can be looked up; not for images, embeddings or thousands of unnamed features.
---

# Machine Learning

Stirring the pile is trying algorithms, settings and features until the score moves. You end up with a slightly better number and no idea what the model knows or whether it answers the question.

A model is a simplified account of how something works. Building one means deciding what to keep and what to leave out, and those decisions come from the problem and the data. The algorithm is usually the easy part.

This is for data where a row is something a person can look up and explain: an order, a customer, a shop's day. With images, embeddings or thousands of unnamed features a row tells you little, so say so and use that field's methods.

## What are we estimating?

The column you've been given may not be the thing you want to know. Sales aren't demand when the shelf was empty. Say what the quantity is, for what unit, over what period and compared with what. If the target is only a stand-in, say how it can mislead.

Know what the model is for, because it changes what counts as good:

- A descriptive model explains or adjusts the data in hand. Use the whole relevant dataset, and context from the same time if it helps to explain. What matters is whether the estimates mean what you say they mean and what the residuals still hold. An association in it isn't a cause.
- A predictive model will meet cases it hasn't seen. Use only what will be known at that moment, and judge it on cases that played no part in building it, set apart the way the future will be.

Don't put a descriptive model through a prediction contest, or offer a good fit as proof that something will predict.

## How did each row get here?

Someone or something produced every record. Who gets into the data and who never does? Which values were measured, typed in, filled by default or worked out from others? Did an earlier decision, perhaps by an older model, shape what we see?

Rows are often not separate pieces of evidence. The same customer, day or shop repeated many times is less information than it looks. And a blank, a zero and "didn't happen" are different things.

## Building variables

A variable should stand for something that could plausibly move the outcome. Ask what someone who knows the business would look at, then construct that: a rate and not a count when exposure differs, a change when the level is history, a gap from what is usual for that shop, a mismatch between two fields.

Think about how variables act together. Do they add up, multiply, or matter only when something else is true? Does the effect level off? Putting in a consequence can wipe out the effect you're after. Putting in something recorded after the outcome, or worked out from it, gives a wonderful fit that means nothing.

Choose the form that matches this, and let the simplest one that does the job win. Where some groups have little data, let them borrow from the rest. A flexible algorithm can find shapes you didn't think of, but it can't tell you that a variable is badly defined.

## Read the cases

A case shows you what you hadn't thought to look for. So look at individual cases before you theorise and whenever you're stuck.

Open what the model gets wrong, in both directions, and read each case whole: every field, the text, the log, the rows around it, a similar case that went right. Would someone who works there find the record believable? Is the model wrong, or the recorded outcome? Look at some it gets right too, since it can be right for a bad reason. Read enough that reasons start to repeat, and keep track of which cases led you to which idea, so that someone else can check.

Then generalise. What kind of case is this? How common is it across all the data, and is the model wrong on most of them? An idea from a few cases is a guess until something else it implies turns out to be true.

The remedy follows from the reason. The model may lack a variable or have the wrong shape. The record or the outcome may be wrong. It may be a different population that needs its own model. Or nobody could have known. "Noise" is a conclusion you reach after looking.

## Why does it say that?

Take a particular answer and trace it. Which inputs pushed it up or down, and against what baseline? Change one input and see if the answer moves the way it should. Compare two cases that look alike and got different answers.

Coefficients, importances and contributions describe the model and not the world. When variables overlap they share or trade credit, and a sign can flip because of what else is in there. If you can't explain an answer to someone in the business, find out why before you trust it.

## Changing it

Change one thing at a time, for a reason, and say which cases it ought to affect.

Then compare old and new on the same cases. Which got better, which got worse, and are they the ones you expected? Regressions deserve as much reading as improvements: they show what the old model had right. A small overall gain can hide a swap of cheap mistakes for expensive ones. If the score rose and the cases you were fixing are still wrong, your reason was wrong.

Tuning is fine for a model you already understand. It doesn't replace understanding one.

## Choosing and trusting

Two models with the same score can be wrong about different things. Read where they disagree. Then go by what the mistakes cost: which direction hurts more, which cases carry the money, whether a rare huge miss is worse than many small ones. You may want different models for different cases.

A score is a summary of cases, so use one that reflects those costs and never let it stand alone. Say what the model is estimating, what drives it, what kinds of case it gets wrong, and where it shouldn't be used. If what remains has no pattern you can explain, say that better answers need information you don't have, and what that might be.
