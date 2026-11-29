#!/usr/bin/env bash
# Label one batch with Codex (gpt-6.2-sol). Usage: scripts/run_llm_labels.sh data/derived/llm_batches/batch_00.jsonl
set -euo pipefail
b="$1"; out="${b%.jsonl}.labels.jsonl"
[ -s "$out" ] && { echo "skip $b"; exit 0; }
{ cat data/derived/llm_batches/LABEL_PROMPT.md; echo; echo "Batch file: $b"; } | \
  codex exec -m gpt-6.2-sol --skip-git-repo-check -s read-only -C "$PWD" -o "$out" - > "${b%.jsonl}.log" 2>&1
echo "done $b -> $(wc -l < "$out") lines"
