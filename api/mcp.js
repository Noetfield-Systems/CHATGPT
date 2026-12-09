const base='https://noetfield-chatgpt-research.vercel.app';
const specs=[
 ['list_research','List source files, pinned revision, hashes and public URLs','/manifest.json'],
 ['get_research_packet','Read all five original requested research documents','/source/RESEARCHER-PACKET.md'],
 ['get_benchmark','Read original objective-stability methodology','/source/benchmarks/OBJECTIVE-STABILITY.md'],
 ['get_synthetic_dataset','Read synthetic paired-dialogue benchmark, with expected labels (not blind evaluation)','/datasets/paired-dialogues.jsonl'],
 ['get_evidence','Read measured paired inference results including failures','/source/receipts/2026-12-08-economic-paired.json'],
 ['get_citation','Read citation metadata','/source/CITATION.cff']
];
const tools=specs.map(([name,description])=>({name,description,inputSchema:{type:'object',properties:{},additionalProperties:false},annotations:{readOnlyHint:true,destructiveHint:false,idempotentHint:true,openWorldHint:false}}));
module.exports=async (req,res)=>{
 res.setHeader('Cache-Control','no-store');
 const origin=req.headers.origin;
 if(origin&&origin!==base&&origin!=='https://research.noetfield.com')return res.status(403).end();
 if(req.method!=='POST'){res.setHeader('Allow','POST');return res.status(405).end();}
 let q=req.body;
 try{if(typeof q==='string')q=JSON.parse(q);}catch{return res.status(400).json({jsonrpc:'2.0',id:null,error:{code:-32700,message:'Parse error'}});}
 const reply=result=>res.status(200).json({jsonrpc:'2.0',id:q.id,result});
 const fail=(code,message)=>res.status(200).json({jsonrpc:'2.0',id:q?.id??null,error:{code,message}});
 if(!q||q.jsonrpc!=='2.0'||typeof q.method!=='string'||Array.isArray(q))return fail(-32600,'Invalid request');
 if(q.id===undefined)return res.status(202).end();
 if(q.method==='initialize')return reply({protocolVersion:['2025-03-26','2025-06-18','2025-11-25'].includes(q.params?.protocolVersion)?q.params.protocolVersion:'2025-11-25',capabilities:{tools:{}},serverInfo:{name:'noetfield-economic-intelligence-research',version:'0.1.0'}});
 if(q.method==='ping')return reply({});
 if(q.method==='tools/list')return reply({tools});
 if(q.method!=='tools/call')return fail(-32601,'Method not found');
 const spec=specs.find(x=>x[0]===q.params?.name);
 const args=q.params?.arguments??{};
 if(!spec||!args||typeof args!=='object'||Array.isArray(args)||Object.keys(args).length)return fail(-32602,'Unknown tool or invalid arguments');
 try{const r=await fetch(base+spec[2],{redirect:'error',signal:AbortSignal.timeout(10000)});if(!r.ok)throw Error('upstream HTTP '+r.status);const body=await r.text();if(body.length>300000)throw Error('Response exceeds configured size');return reply({content:[{type:'text',text:body}]});}
 catch(e){return reply({isError:true,content:[{type:'text',text:'Public source unavailable: '+e.message}]});}
};
