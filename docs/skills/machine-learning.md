# Machine Learning

Use `machine-learning` to build, improve, explain or choose a model. It asks what is being estimated and how the data came about, builds variables that mean something, and reads actual cases, rather than trying algorithms and settings until the AUC moves.

## Use it

```text
The AUC isn't good enough. Improve this model.
Which of these two models should I use?
Why is this forecast so bad for small stores?
```

It is meant for models where a row is an order, a customer or a shop's day that someone can look up and explain. It is not meant for images, embeddings or thousands of unnamed features, where reading a row tells you little.

It treats descriptive models (the whole dataset, residuals, what the estimates mean) and predictive ones (only what is known at the time, judged on unseen cases) as different jobs.

## What it does

It teaches judgement and doesn't lay down steps. The parts are:

- What the target really measures, and what the model is for
- How each row came to exist, and who never makes it into the data
- Variables that stand for something, and how they act together
- Reading individual cases whole, and generalising from them
- Testing an explanation against counterexamples and rival explanations
- Rebuilding a particular answer, and finding the assumptions it hangs on
- Changing one idea at a time and refitting the whole model, with no corrections stacked on top, and reading what got worse as well as what got better
- Checking that answers survive another seed or sample, and that live inputs match the ones it learned from
- Choosing by what the mistakes cost, and saying how far the findings travel

## Where it came from

Karthik has been complaining about ["stirring the pile"](https://xkcd.com/1838/) since 2017. The method is the one he used with his data science team, where the review of a model meant opening up a couple of hundred wrong classifications and reading them. He wrote about it in [Observing the data](https://artofdatascience.substack.com/p/observing-the-data) (2024) and in "Anecdotes and data" (2026). The parts on checking a pattern and on competing models began in his service-request forecasting notebooks from 2019.

This skill replaces `model-diagnosis`. That one covered much of the same ground, but smaller models often did not load it when asked for a better AUC.

## Testing it

[`machine-learning/evals`](../../machine-learning/evals/) has eight business problems, seven made up and one real. Six of the seven have causes planted in the records and one has nothing to find. See its README for how to run them, and the [devlog](../../DEVLOG.md) for what happened.

## Related skills

`exploratory-notebook` is for exploring a dataset. `karthik-analysis-planner` defines a question in advance. `karthik-r-analysis-style` covers how the R notebook is written, and `karthik-data-visualization` makes the charts that get shown to others.
