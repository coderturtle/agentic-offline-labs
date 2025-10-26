# Lab 04 — ARB: Architecture Drift & Flow
Detect drift vs baseline and generate an up-to-date Mermaid flow.

**Run (from repo root)**
```bash
node development/labs/04-arb-drift/tools/scan_server.js ./examples/node-service/src/server.js > development/labs/04-arb-drift/tools/discovered.json
node development/labs/04-arb-drift/tools/compare_architecture.js development/labs/04-arb-drift/tools/discovered.json development/labs/04-arb-drift/baseline/architecture.json development/labs/04-arb-drift/tools/drift-report.md
node development/labs/04-arb-drift/tools/generate_flow_mermaid.js development/labs/04-arb-drift/tools/discovered.json development/labs/04-arb-drift/tools/flow.md
```

**Deliverables**
- `drift-report.md`
- `flow.md`
- ADR describing the decision.
