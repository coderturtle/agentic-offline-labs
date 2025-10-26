// Minimal endpoint scanner (no deps).
import fs from 'node:fs';
const file = process.argv[2] || '../../../examples/node-service/src/server.js';
const src = fs.readFileSync(new URL(file, import.meta.url), 'utf-8');
const regex = /url\.pathname\s*===\s*['"]([^'"]+)['"]/g;
const endpoints = []; let m;
while ((m = regex.exec(src)) !== null) endpoints.push({ path: m[1], method: 'GET' });
console.log(JSON.stringify({ discoveredAt: new Date().toISOString(), endpoints }, null, 2));
