# Exploratory Notebook

Ask most LLMs to explore a dataset and you get the number of rows, the share of missing values, a histogram per column and a correlation heatmap. You now know a lot about the file and nothing about the thing the file describes.

`exploratory-notebook` makes the assistant explore the way an analyst does: ask a question, turn it into a data question, run one chunk, look at what came out, and let that decide the next question.

## Use it

```text
Explore this data.
What's interesting in here?
Keep digging into why the weekend numbers are different.
```

## What it enforces

- **One probe at a time.** The next chunk isn't written until the last one's output has been read, plots included. Most bad EDA comes from writing the whole notebook first.
- **Start with the subject.** The first chunk is what anyone who knows the domain would ask.
- **Depth first, and lopsided.** One thread might go nine levels deep while others die after one. Dead ends stay in.
- **Data quality when it bites.** Missing values come up if they change an answer.

The test for the finished notebook: could it have been written without running anything?

## Where it came from

Karthik's hand-written notebooks from before 2026, mainly one on election results where he wrote down why he was asking each question as he went - a tree of hypotheses, traversed depth first, where "the next steps can also be a null set".

## Related skills

`karthik-r-analysis-style` covers how the notebook is written, `chart-explainer` the note under each plot. `dataset-question-generator` is for when you want a list of questions rather than an exploration.
