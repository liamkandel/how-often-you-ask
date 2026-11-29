#!/usr/bin/env bash
# Download the datasets used in this project into data/raw/ (not committed to git).
#   - Liu et al. 2026 public release (GitHub, no license file: analyze locally, do not redistribute)
#   - StudyChat (Hugging Face, CC BY 4.0, gated: log in with `.venv/bin/hf auth login` and accept the
#     terms at https://huggingface.co/datasets/wmcnicho/StudyChat first)
# Usage: bash scripts/00_get_data.sh
set -euo pipefail
mkdir -p data/raw

if [ ! -d data/raw/liu2026 ]; then
  git clone https://github.com/graliuce/ai_assistance_experiments.git data/raw/liu2026
  git -C data/raw/liu2026 checkout 3a59afc9e41a568ba3924a5ed4454ee6a23e4ecd   # version used in the report
fi

.venv/bin/hf download wmcnicho/StudyChat --repo-type dataset \
  --revision 24d7987d9fbb30d9da12acc53455a10f1cdd2d7f \
  --local-dir data/raw/studychat \
  --include "README.md" "LICENSE" "scores/*" "dialogues/*"

echo "Data ready in data/raw/"
