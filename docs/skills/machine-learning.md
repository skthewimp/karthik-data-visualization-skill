# Machine Learning

Use `machine-learning` to build, improve or choose a model. It works by opening the cases the model got wrong and reading them, rather than trying algorithms and settings until the AUC moves.

## Use it

```text
The AUC isn't good enough. Improve this model.
Which of these two models should I use?
Why is this forecast so bad for small stores?
```

It is meant for models where a row is an order, a customer or a shop's day that someone can look up and explain. It is not meant for images, embeddings or thousands of unnamed features, where reading a row tells you little.

It works on forecasts (errors on cases the model hasn't seen) and on explanatory models (residuals on all the data).

## What it does

A plain model is fitted, or the existing one used, only to get some misses. Dozens are pulled up on each side and read whole, along with whatever surrounds them: the log, the rows before and after, the same customer's other records, a similar case that went right. Notes go into `case-notes.md`, one line a case, so you can see what was read and argue with it.

Cases with the same reason become a pile, and each pile is counted on all the data. The remedy depends on the pile. The model may lack a variable, or the record may be wrong, or the outcome itself may be. Then the same cases are pulled up again to see if they got better, and a fresh lot is read from what is still wrong. When nothing repeats, it says the data has no more to give.

The report leads with the kinds of case, with examples. The score comes last.

## Where it came from

Karthik has been complaining about ["stirring the pile"](https://xkcd.com/1838/) since 2017. The method is the one he used with his data science team, where the review of a model meant opening up a couple of hundred wrong classifications and reading them. He wrote about it in [Observing the data](https://artofdatascience.substack.com/p/observing-the-data) (2024) and in "Anecdotes and data" (2026). The parts on checking a pattern and on competing models began in his service-request forecasting notebooks from 2019.

This skill replaces `model-diagnosis`. That one covered much of the same ground, but smaller models often did not load it when asked for a better AUC.

## Testing it

[`machine-learning/evals`](../../machine-learning/evals/) has eight business problems, seven made up and one real. Six of the seven have causes planted in the records and one has nothing to find. See its README for how to run them, and the [devlog](../../DEVLOG.md) for what happened.

## Related skills

`exploratory-notebook` is for exploring a dataset. `karthik-analysis-planner` defines a question in advance. `karthik-r-analysis-style` covers how the R notebook is written, and `karthik-data-visualization` makes the charts that get shown to others.
