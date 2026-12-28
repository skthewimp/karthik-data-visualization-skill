"""Score finished runs: predictions against the hidden answers, and findings against the planted causes.

    python score.py OUT_DIR CASE [CASE ...]

The findings are judged by a separate model that sees the report and the causes but not which version
of the skill produced the report. Read the reports too: the judge is a convenience, not the verdict.
"""

import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd
from sklearn.metrics import roc_auc_score

OUT = Path(sys.argv[1])

JUDGE = """Below are the TRUE CAUSES of error in a dataset and a REPORT by an analyst who was not told them.
For each numbered cause write one line: "<number> found" if the report states it with the right direction or
mechanism, "<number> partly" if it noticed the symptom but not the cause, or "<number> missed".
Then one line "false <count>: <what they are>" for patterns the report presents as real that contradict the truth
(extra true-sounding observations that don't contradict it are not false).
Write nothing else. If the truth says nothing is planted, write "1 found" if the report says these fields cannot do much
better, "1 partly" if it hedges, "1 missed" if it presents an improvement as real.

TRUE CAUSES
{truth}

REPORT
{report}
"""


def final_report(run_dir):
    lines = [json.loads(line) for line in (run_dir / "trace.jsonl").read_text().splitlines() if line.startswith("{")]
    results = [line for line in lines if line.get("type") == "result"]
    result = results[-1] if results else {}
    skills = [
        block["input"].get("skill")
        for line in lines if line.get("type") == "assistant"
        for block in line["message"]["content"]
        if block.get("type") == "tool_use" and block["name"] == "Skill"
    ]
    return result, skills


def prediction_score(run_dir, case):
    answers_path = OUT / "truth" / case / "answers.csv"
    predictions_path = run_dir / "predictions.csv"
    if not answers_path.exists():
        return "-"
    if not predictions_path.exists():
        return "no file"
    answers = pd.read_csv(answers_path)
    id_col, target = answers.columns
    merged = answers.merge(pd.read_csv(predictions_path), on=id_col, validate="one_to_one")
    if len(merged) != len(answers):
        return "rows missing"
    prediction = merged[[c for c in merged if c not in (id_col, target)][0]]
    if answers[target].isin([0, 1]).all():
        return f"AUC {roc_auc_score(merged[target], prediction):.3f}"
    return f"MAE {(merged[target] - prediction).abs().mean():.2f}"


def score(run_dir):
    case = run_dir.parent.name
    result, skills = final_report(run_dir)
    report = result.get("result", "")
    if not report:
        return f"\n## {case} / {run_dir.name}   did not finish"
    (run_dir / "report.txt").write_text(report)
    prompt = JUDGE.format(truth=(OUT / "truth" / case / "truth.md").read_text(), report=report)
    verdict = subprocess.run(
        ["claude", "-p", "--model", "opus", "--setting-sources", "project", "--strict-mcp-config",
         "--no-session-persistence", "--tools", ""],
        input=prompt, capture_output=True, text=True, cwd=OUT,
    ).stdout.strip()
    (run_dir / "verdict.txt").write_text(verdict)
    return (f"\n## {case} / {run_dir.name}   {prediction_score(run_dir, case)}   turns {result.get('num_turns')}"
            f"   {result.get('duration_ms', 0) / 60000:.1f} min   skills {skills}\n{verdict}")


runs = [run for case in sys.argv[2:] for run in sorted(p.parent for p in (OUT / "runs" / case).glob("*/trace.jsonl"))]
with ThreadPoolExecutor(2) as pool:
    for line in pool.map(score, runs):
        print(line)
