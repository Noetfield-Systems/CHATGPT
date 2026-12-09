import fs from 'node:fs';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
const out='public-review';
const dirs=['research','benchmarks','receipts','runtime','src','tests','incidents','.github/workflows'];
const root=['README.md','RESEARCHER-START-HERE.md','RESEARCHER-PACKET.md','wrangler.jsonc'];
const walk=d=>fs.readdirSync(d,{withFileTypes:true}).flatMap(e=>e.isDirectory()?walk(path.join(d,e.name)):e.isFile()?[path.join(d,e.name)]:[]);
const files=[...root,...dirs.flatMap(walk)].sort();
const sha=process.env.VERCEL_GIT_COMMIT_SHA||execFileSync('git',['rev-parse','HEAD'],{encoding:'utf8'}).trim();
const origin=process.env.VERCEL_PROJECT_PRODUCTION_URL?'https://'+process.env.VERCEL_PROJECT_PRODUCTION_URL:'';
const source='https://github.com/Noetfield-Systems/CHATGPT';
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
function write(p,data){const f=path.join(out,p);fs.mkdirSync(path.dirname(f),{recursive:true});fs.writeFileSync(f,data);}
function page(title,body,url){return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>'+esc(title)+' | Noetfield Systems Research</title><meta name="description" content="Independent research on principal-aligned economic intelligence, objective fidelity, agent evaluation, and reproducible evidence.">'+(origin?'<link rel="canonical" href="'+esc(origin+url)+'">':'')+'<style>body{font:17px/1.65 system-ui,sans-serif;color:#202b32;background:#fafaf8;max-width:1000px;margin:0 auto;padding:32px 20px}a{color:#155a78;overflow-wrap:anywhere}pre{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit;background:white;border:1px solid #deded9;padding:20px}header{border-bottom:1px solid #bbb;padding-bottom:14px}small{color:#52616a}li{margin:5px 0}</style></head><body><header><a href="/">Noetfield Systems / Research archive</a></header><main><h1>'+esc(title)+'</h1>'+body+'</main><footer><hr><small>Source revision: '+esc(sha)+' · <a href="'+source+'/tree/'+esc(sha)+'">GitHub source</a></small></footer></body></html>';}
const manifest=files.map(p=>{const bytes=fs.readFileSync(p);const h=createHash('sha256').update(bytes).digest('hex');write('source/'+p,bytes);if(p.endsWith('.md')){const t=bytes.toString('utf8');write('read/'+p+'.html',page(t.split('\n')[0].replace(/^#+\s*/,''),'<p><a href="/source/'+esc(p)+'">Original Markdown</a> · <a href="'+source+'/blob/'+sha+'/'+esc(p)+'">Pinned source</a></p><pre>'+esc(t)+'</pre>','/read/'+p+'.html'));}return {path:p,bytes:bytes.length,sha256:h,url:'/source/'+p,html:p.endsWith('.md')?'/read/'+p+'.html':null};});
const list=manifest.map(f=>'<li><a href="'+esc(f.html||f.url)+'">'+esc(f.path)+'</a> · <a href="'+esc(f.url)+'">original</a></li>').join('');
write('index.html',page('Economic Intelligence & Objective Fidelity','<p>Public independent-review archive of Noetfield Systems. Read research, methodology, original evidence, negative results and executable reference code without an account or JavaScript.</p><p><a href="/read/RESEARCHER-PACKET.md.html">Complete researcher packet</a> · <a href="/source/RESEARCHER-PACKET.md">Raw packet</a> · <a href="/manifest.json">Machine-readable manifest</a> · <a href="/llms.txt">Agent index</a></p><p>Observed outputs, founder testimony, hypotheses and measured results are distinct. This archive does not establish hidden training mechanisms.</p><h2>All source material</h2><ul>'+list+'</ul>','/'));
write('manifest.json',JSON.stringify({repository:source,source_commit:sha,files:manifest},null,2)+'\n');
write('llms.txt','# Noetfield Systems — Economic Intelligence Research\n\n> Independent review archive. Read the original documents and distinguish testimony, hypotheses and measured results.\n\n## Sources\n'+manifest.map(f=>'- ['+f.path+']('+(origin||'')+f.url+')').join('\n')+'\n');
write('robots.txt','User-agent: *\nAllow: /\n'+(origin?'Sitemap: '+origin+'/sitemap.xml\n':''));
if(origin)write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+['/',...manifest.filter(f=>f.html).map(f=>f.html)].map(p=>'<url><loc>'+esc(origin+p)+'</loc></url>').join('')+'</urlset>');
console.log('Published',manifest.length,'original files from',sha);
