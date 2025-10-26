# Agentic Offline Labs
**An offline R&D system for agentic development (Claude via Bedrock + GitHub Copilot)**

Everything you need to learn, prototype, and review agentic SDLC patterns **without internet**: saved docs, curated resources, real-world case studies, step-by-step labs, runnable examples, and reusable components.

## Sections
- `research/` — downloaded docs/blogs, curated resources, real-world case studies.
- `development/` — step-by-step labs (Foundations, Intermediate, Pro, ARB drift & flow).
- `tools/` — Claude Code, GitHub Copilot, Bedrock notes and offline tips.
- `examples/` — zero-dependency Node + Python examples.
- `components/` — reusable prompts, subagents, templates (ADR, CLAUDE.md), scripts.
- `data/offline-index.md` — track what you downloaded and when.

## Quick Start
```bash
# Node example (offline)
cd examples/node-service && node --test

# Python example (offline)
cd ../python-cli && python -m unittest discover -s tests -t .

# ARB drift & flow (from repo root)
node development/labs/04-arb-drift/tools/scan_server.js ./examples/node-service/src/server.js > development/labs/04-arb-drift/tools/discovered.json
node development/labs/04-arb-drift/tools/compare_architecture.js development/labs/04-arb-drift/tools/discovered.json development/labs/04-arb-drift/baseline/architecture.json development/labs/04-arb-drift/tools/drift-report.md
node development/labs/04-arb-drift/tools/generate_flow_mermaid.js development/labs/04-arb-drift/tools/discovered.json development/labs/04-arb-drift/tools/flow.md
```

## Requirements
- Node 18+ and Python 3.11+
- Editor (VS Code recommended)

See `research/`, `development/`, `tools/`, `examples/`, and `components/` for folder-specific guides.
