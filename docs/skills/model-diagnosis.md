# Model Diagnosis

Use `model-diagnosis` when several models compete for the same job, or when one model needs to get better. It looks at the distribution of errors, finds where each model goes wrong and why, and lets that decide both the choice and the next change. Average scores come in at the end.

## Use it

```text
Which of these two models should I use?
Why is this model so bad for small stores?
How do I improve this regression?
```

It is meant for business models, where a row is a shop, a customer or a film that someone can look up and explain. It is not meant for scientific models with very many dimensions, where reading rows and cutting by field stops being informative.

It works on explanatory models (residuals on all the data) and on forecasts (errors on cases the model hasn't seen).

## What it does

It puts the signed errors of every model next to the data, one row per case, and starts with the shape of the errors. Then it pulls up individual cases the model got wrong, reads a bunch, and groups them by the reason. Each group is counted on all the cases, then set aside, and a fresh bunch is read from what is still wrong. It also looks at where else the errors live and where the models disagree. A pattern gets an explanation, the explanation gets tested somewhere else, and the model changes in the one way the explanation calls for. Then it looks at the new errors.

If the errors are only noise it says so and stops.

## Where it came from

Karthik's service-request forecasting notebooks from 2019 go through four rounds of this. Forecasts are plotted against actuals by category. A regression gets thrown out because it misses the seasons. Monthly bias is separated from annual bias, since only the first is seasonality, and is used as a correction only where it is consistent across brands. The last section is called "Analyse the forecasts and see where we're going wrong" and sorts the misses by size. A later film forecast asks "Who does Friday get wrong?" and finds different reasons for the misses in each direction, plus one that was a hole in the tracking.

## Related skills

`exploratory-notebook` is for exploring a dataset. `karthik-analysis-planner` defines a question in advance. `karthik-r-analysis-style` covers how the R notebook is written, and `karthik-data-visualization` makes the charts that get shown to others.
