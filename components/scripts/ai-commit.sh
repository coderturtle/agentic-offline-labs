#!/usr/bin/env bash
set -euo pipefail
BRANCH=$(git rev-parse --abbrev-ref HEAD)
if git diff --quiet && git diff --cached --quiet; then echo "No changes."; exit 0; fi
if command -v node >/dev/null 2>&1; then (cd examples/node-service && node --test || true); fi
if command -v python >/dev/null 2>&1; then python -m unittest discover -s examples/python-cli/tests -t . || true; fi
MSG="chore: checkpoint $(date +%Y-%m-%dT%H:%M) on $BRANCH"
git add -A && git commit -m "$MSG" || true
git push -u origin "$BRANCH" || true
