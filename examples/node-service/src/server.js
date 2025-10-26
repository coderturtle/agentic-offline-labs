import http from 'node:http'; import { add, titleCase } from './util.js';
export function createServer(port=0){
  const server=http.createServer((req,res)=>{
    const url=new URL(req.url,`http://${req.headers.host}`);
    if(url.pathname==='/health'){res.writeHead(200,{'content-type':'application/json'});return res.end(JSON.stringify({ok:true}));}
    if(url.pathname==='/add'){const a=Number(url.searchParams.get('a')); const b=Number(url.searchParams.get('b'));
      if(!Number.isFinite(a)||!Number.isFinite(b)){res.writeHead(400);return res.end('bad input');}
      res.writeHead(200,{'content-type':'application/json'}); return res.end(JSON.stringify({result:add(a,b)}));}
    if(url.pathname==='/title-case'){const t=url.searchParams.get('text')??''; res.writeHead(200,{'content-type':'application/json'});
      return res.end(JSON.stringify({result:titleCase(t)}));}
    res.writeHead(404); res.end('not found'); });
  return new Promise(r=>server.listen(port,()=>r(server)));
}