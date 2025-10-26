import fs from 'node:fs';
const discoveredPath = process.argv[2] || './discovered.json';
const outMd = process.argv[3] || './flow.md';
const d = JSON.parse(fs.readFileSync(discoveredPath,'utf-8'));
let lines = ['# Application Flow (Mermaid)','```mermaid','flowchart TD','  A[Client] -->|HTTP GET| B[Node Service Router]'];
for (const ep of d.endpoints){ const id = ep.path.replace(/[^a-z0-9]/gi,'_'); lines.push(`  B -->|${ep.path}| ${id}[Handler ${ep.path}]`); }
lines.push('```'); fs.writeFileSync(outMd, lines.join('\n'), 'utf-8'); console.log(outMd);
