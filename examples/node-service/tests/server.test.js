import { test, strictEqual, ok } from 'node:test'; import { createServer } from '../src/server.js';
test('health', async()=>{const s=await createServer(0); const {port}=s.address(); const r=await fetch(`http://localhost:${port}/health`);
strictEqual(r.status,200); const j=await r.json(); ok(j.ok); s.close();});
test('/add validates input', async()=>{const s=await createServer(0); const {port}=s.address(); const r=await fetch(`http://localhost:${port}/add?a=Infinity&b=1`);
strictEqual(r.status,400); s.close();});