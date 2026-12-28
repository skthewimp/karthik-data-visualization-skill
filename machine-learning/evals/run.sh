#!/usr/bin/env bash
# One clean Claude Code run on one case, without your own settings, MCP servers or other skills.
#
#   run.sh OUT_DIR CASE LABEL MODEL REP [SKILL_FILE]
#
# OUT_DIR is where build_cases.py wrote the cases. LABEL is your name for the version being tried.
# Leave out SKILL_FILE to run without the skill; otherwise give its full path.
# The model runs code without asking, so use a folder with nothing else in it.
set -euo pipefail

out="$(cd "$1" && pwd)"
case_name=$2 label=$3 model=$4 rep=$5 skill_file=${6:-}
time_limit_seconds=420

work="$out/runs/$case_name/$label-$model-$rep"
trace="$out/traces/$case_name--$label-$model-$rep.jsonl"
rm -rf "$work"
mkdir -p "$work" "$out/traces"
cp "$out/cases/$case_name/"* "$work/"

if [[ -n "$skill_file" ]]; then
  name=$(sed -n 's/^name: //p' "$skill_file" | head -1)
  mkdir -p "$work/.claude/skills/$name"
  cp "$skill_file" "$work/.claude/skills/$name/SKILL.md"
fi

# The trace is kept out of the working folder until the run ends, so that the model can't read it
cd "$work"
perl -e 'alarm shift; exec @ARGV' "$time_limit_seconds" \
  claude -p "$(cat "$out/truth/$case_name/prompt.txt")" \
  --model "$model" \
  --setting-sources project \
  --strict-mcp-config \
  --no-session-persistence \
  --permission-mode bypassPermissions \
  --disallowedTools Agent WebSearch WebFetch \
  --output-format stream-json \
  --verbose \
  < /dev/null > "$trace" 2> "$trace.err" || echo "did not finish: $work"
mv "$trace" "$work/trace.jsonl"
