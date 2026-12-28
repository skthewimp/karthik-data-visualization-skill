# Test problems for `machine-learning`

Eight business problems. Each has a dataset, usually a baseline model, and a request worded the way a manager would word it. Seven are made up, and in six of those the causes of error are planted, so you can check whether they were found. `clinic_no_shows` has nothing to find and the right answer is to stop. `taxi_fares` is real.

```bash
python build_cases.py OUT_DIR
./run.sh OUT_DIR repair_visits with-skill haiku 1 /full/path/to/SKILL.md
./run.sh OUT_DIR repair_visits without haiku 1
python score.py OUT_DIR repair_visits
```

Building and scoring need pandas, scikit-learn and seaborn. Running and scoring need Claude Code.

A run takes 1 to 7 minutes and a few can go at once. Read `report.txt` and `case-notes.md` as well as the scores: did it open cases, and are the reasons in the notes real? Larger models find most of the planted causes without any skill, so try a smaller one when you want to see a difference.

These are test cases and not a specification. Don't add a rule to the skill because one of them failed (see [`docs/what-not-to-do.md`](../../docs/what-not-to-do.md)).
