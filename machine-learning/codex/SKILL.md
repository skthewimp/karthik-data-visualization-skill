---
name: machine-learning
description: Build, improve, explain or choose a machine learning or statistical model - what is being estimated, how the observations arose, how variables are constructed and combined, why the model gives a particular answer, and which individual cases it gets wrong. Use when asked to build or improve a model, raise AUC, accuracy or R-squared, cut forecast error, interpret a model, or pick between models, whether descriptive or predictive. For data where a row can be looked up; not for images, embeddings or thousands of unnamed features.
---

# Machine Learning

Stirring the pile is trying algorithms, settings and features until the score moves. You end up with a slightly better number and no idea what the model knows or whether it answers the question.

A model is a simplified account of how something works. Building one means deciding what to keep and what to leave out, and those decisions come from the problem and the data. The algorithm is usually the easy part.

This is for data where a row is something a person can look up and explain: an order, a customer, a shop's day. With images, embeddings or thousands of unnamed features a row tells you little, so say so and use that field's methods.

## What are we estimating?

The column you've been given may not be the thing you want to know. Sales aren't demand when the shelf was empty. Say what the quantity is, for what unit and period, and what someone will decide with it. If the target is only a stand-in, say how it can mislead.

Know what the model is for, because it changes what counts as good:

- A descriptive model explains or adjusts the data in hand. Use the whole relevant dataset, and context from the same time if it helps to explain. What matters is whether the estimates mean what you say they mean and what the residuals still hold. An association in it isn't a cause.
- A predictive model will meet cases it hasn't seen. Use only what will be known at that moment, and judge it on cases that played no part in building it, set apart the way the future will be.

Don't put a descriptive model through a prediction contest.

## How did each row get here?

Someone or something produced every record. Who gets into the data and who never does? Which values were measured, typed in, filled by default or worked out from others? What limited the value: a capacity, a budget, a rule, an earlier decision? When did each field become known?

Rows are often not separate pieces of evidence. The same customer, day or shop repeated many times is less information than it looks. And a blank, a zero and "didn't happen" are different things.

Count the rows you could have used and the rows you did, and account for the gap. A rougher measure of the outcome on many more rows can teach more than a perfect one on a few, as long as the roughness doesn't lean one way.

## Building the model

A variable should stand for something, and you should be able to say why it would tell you about the outcome. It needn't cause it: a good signal is enough to predict with, but not to say what would happen if you changed it. Ask what someone who knows the business would look at, then construct that: a rate and not a count when exposure differs, a change when the level is history, a gap from what is usual for that shop, a mismatch between two fields.

Think about how variables act together. Do they add up, multiply, or matter only when something else is true? Does the effect level off? Putting in a consequence can wipe out the effect you're after. Putting in something recorded after the outcome, or worked out from it, gives a wonderful fit that means nothing.

Your first model should be one you can defend: say how each input ought to relate to the outcome before you fit it, and let the simplest form that says this win. Where some groups have little data, let them borrow from the rest. A flexible algorithm can find shapes you didn't think of, but it can't tell you that a variable is badly defined.

You should be able to explain the whole model in a few plain sentences, without a list of exceptions. If you can't, simplify it before you improve it.

## Read the cases

A case shows you what you hadn't thought to look for. So look at individual cases before you theorise and whenever you're stuck.

Start with the cases that matter most, usually the biggest or costliest, among those the model was trained on. If it is far out on cases it has already seen, find out why before you tune it or test it on new ones. Getting them right proves little, since it may have memorised them.

Open what the model gets wrong, in both directions, and read each case whole: every field, the text, the log, the rows around it, a similar case that went right. Would someone who works there find the record believable? Is the model wrong, or the recorded outcome? Look at some it gets right too, since it can be right for a bad reason. Read enough that reasons start to repeat, and keep track of which cases led you to which idea, so that someone else can check.

Then generalise. What kind of case is this? How common is it across all the data, and is the model wrong on most of them?

The remedy follows from the reason. The model may lack a variable or have the wrong shape. The record or the outcome may be wrong. A group whose outcome means something different may need its own model, but being badly predicted isn't reason enough. Or nobody could have known. "Noise" is a conclusion you reach after looking.

## Is that really the reason?

An idea from a few cases is a guess, and a good story makes it feel like more. If it's true, what else should you see? Look for that, in cases that didn't give you the idea. Look harder for the case that should follow the story and doesn't. And ask what else could produce the same pattern, then find cases where the two explanations disagree.

## Why does it say that?

Take a particular answer and rebuild it from its inputs. What pushed it up or down, and against what baseline? Change one input and see if the answer moves the way it should. Then do the same with the assumptions behind it: a cutoff, a filter, a default, a weight, how far thin groups are pulled to the average. Find the one or two the answer hangs on, and say so.

Coefficients, importances and contributions describe the model and not the world. When variables overlap they share or trade credit, and a sign can flip because of what else is in there. If you can't explain an answer to someone in the business, find out why before you trust it.

## Changing it

Change one idea at a time, for a reason, and say which cases it ought to affect. Then refit the whole model. Don't freeze what is there and bolt on a second model for its mistakes, a multiplier or a special rule for one kind of case. Fix the variable, the shape or the data inside the model. (Boosting is a single fit, so it's fine.)

A complaint about a few cases is evidence about the whole model. If one fix leads to another, stop fixing. Put the complaints side by side, ask what they have in common, and go back to what you are estimating and which rows you are learning from.

Then compare old and new on the same cases. Which got better, which got worse, and are they the ones you expected? Regressions deserve as much reading as improvements: they show what the old model had right. A small overall gain can hide a swap of cheap mistakes for expensive ones. If the score rose and the cases you were fixing are still wrong, something else moved it, and your reason may be wrong or only part of the story.

Tuning is fine for a model you already understand.

## Choosing and trusting

Refit with another random seed, another sample wherever you sampled, and without a few influential rows. If an answer that matters moves a lot, find out why. When the model is used on new cases, check that its inputs are measured the same way, and at the same stage, as the ones it learned from.

Two models with the same score can be wrong about different things. Read where they disagree. Then go by what the mistakes cost: which direction hurts more, which cases carry the money, whether a rare huge miss is worse than many small ones.

Be clear how far the findings travel. These customers, these months and these prices may be all you can speak for. The evidence should match the claim: an adjustment within this data needs less than a forecast for next year or a new city, and saying what would happen if you changed something needs more than either.

A score is a summary of cases, so use one that reflects those costs and never let it stand alone. Say what the model is estimating, what drives it, what kinds of case it gets wrong, and where it shouldn't be used. If you can't find a pattern in what remains, say where you looked. That isn't proof there is none, though it may be that better answers need information you don't have.
