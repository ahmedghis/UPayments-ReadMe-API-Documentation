#!/usr/bin/env bash
# Runs every docs check locally, the same way the GitHub workflow does.
# Usage (from the repository root): bash .github/docs-validation/run_all.sh
cd "$(git rev-parse --show-toplevel)" || exit 1
status=0
echo "== Content checks";  python3 .github/docs-validation/validate_docs.py || status=1
echo; echo "== OpenAPI";      npx -y @readme/cli@0.6.1 --no-check oas:validate --dereference || status=1
echo; echo "== Code examples"; python3 .github/docs-validation/code_examples.py || status=1
echo; echo "== Mermaid"
npm install --prefix .github/docs-validation/mermaid --no-package-lock --no-audit --no-fund --silent \
  && node .github/docs-validation/mermaid/check_mermaid.mjs || status=1
exit $status
