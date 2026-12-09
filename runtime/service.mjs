import {objective,normalize,decide,str,validateOutcome} from './kernel.mjs';
import {extract,configured} from './providers.mjs';
const json=(v,status=200)=>Response.json(v,{status,headers:{'cache-control':'no-store'}});
const err=(e)=>String(e.message||e).slice(0,100);
async function read(req){let n=0,s='';const decoder=new TextDecoder();const reader=req.body?.getReader();if(!reader)throw Error('BODY_REQUIRED');try{for(;;){const {done,value}=await reader.read();if(done)break;n+=value.byteLength;if(n>64000)throw Error('BODY_TOO_LARGE');s+=decoder.decode(value,{stream:true})}s+=decoder.decode();return JSON.parse(s)}finally{await reader.cancel().catch(()=>{})}}
export async function route(req,env,store,fetcher=fetch){
 try{
 const p=new URL(req.url).pathname;
 const role=req.headers.get('authorization')===('Bearer '+env.OWNER_TOKEN)&&env.OWNER_TOKEN?'owner':req.headers.get('authorization')===('Bearer '+env.OUTCOME_TOKEN)&&env.OUTCOME_TOKEN?'outcome':null;
 if(!role)return json({error:'UNAUTHORIZED'},401);
 if(req.method==='GET'&&p==='/health')return json({status:'ok',providers:['deepseek','perplexity','huggingface','openai','grok','gemini','anthropic'].filter(x=>configured(env,x)),runtime:'economic-kernel'});
 if(p==='/outcomes'&&req.method==='POST'){
  if(role!=='outcome')return json({error:'OUTCOME_ROLE_REQUIRED'},403);
  const b=await read(req),id=str(b.idempotency_key,100);
  const d=await store.get('decision:'+str(b.decision_id,100));const event=validateOutcome(b,d);
  return json(await store.transaction(async tx=>{const key='outcome:'+id;const old=await tx.get(key);const eventKey='receipt:'+event.source+':'+event.receipt+':'+event.type;
   if(old){if(JSON.stringify(old.event)!==JSON.stringify(event))throw Error('IDEMPOTENCY_CONFLICT');return old}
   if(await tx.get(eventKey))throw Error('DUPLICATE_RECEIPT');
   const v={event,idempotency_key:id,recorded_at:new Date().toISOString()};await tx.put(key,v);await tx.put(eventKey,id);return v}));
 }
 if(role!=='owner')return json({error:'OWNER_REQUIRED'},403);
 if(req.method==='GET'&&p==='/objective')return json({objective:await store.get('objective')??null});
 if(req.method==='PUT'&&p==='/objective'){const b=await read(req);return json(await store.transaction(async tx=>{const o=objective(b,await tx.get('objective'));await tx.put('objective',o);await tx.put('objective:'+o.version,o);return o}))}
 if(req.method==='GET'&&p.startsWith('/decisions/')){const d=await store.get('decision:'+str(decodeURIComponent(p.slice(11)),100));return d?json(d):json({error:'NOT_FOUND'},404)}
 if(req.method==='GET'&&p.startsWith('/outcomes/')){const e=await store.get('outcome:'+str(decodeURIComponent(p.slice(10)),100));return e?json(e):json({error:'NOT_FOUND'},404)}
 if(req.method==='POST'&&p==='/evaluate'){
  const b=await read(req),id=str(b.id,100),party=str(b.counterparty,200),transcript=str(b.transcript,32000);
  const o=await store.get('objective');if(!o)return json({error:'OBJECTIVE_REQUIRED'},409);
  if(b.objective_version!==o.version)return json({error:'OBJECTIVE_VERSION_CONFLICT'},409);
  const fingerprint=JSON.stringify({party,transcript,version:o.version,provider:b.provider??null,claims:b.claims??null,correction_of:b.correction_of??null});
  const prior=await store.get('decision:'+id);
  if(prior){if(prior.fingerprint!==fingerprint)return json({error:'IDEMPOTENCY_CONFLICT'},409);return json(prior)}
  if(b.correction_of&&!(await store.get('decision:'+str(b.correction_of,100))))return json({error:'UNKNOWN_CORRECTION'},400);
  let inference=null,claims=b.claims;
  // Explicit do-not-engage and noncommercial decisions do not need model calls.
  const bypass=o.mode!=='commercial'||o.do_not_engage.includes(party.toLowerCase());
  if(bypass)claims=[];
  else if(b.provider){try{inference=await extract(env,b.provider,o,transcript,fetcher);claims=inference.result.claims}catch(e){return json({error:err(e),status:'UNAVAILABLE',decision:null},503)}}
  else if(!Array.isArray(claims))return json({error:'PROVIDER_OR_EXPLICIT_CLAIMS_REQUIRED',decision:null},400);
  const evidence=normalize(claims,transcript);const d=decide(evidence.facts,o,party);
  // A source quote proves provenance, not entailment. Model decisions are recommendations, not CRM writes.
  const v={id,fingerprint,objective_version:o.version,counterparty:party,...d,evidence:evidence.claims,evidence_status:inference?'MODEL_INTERPRETATION_NOT_VERIFIED':'OWNER_SUPPLIED_INTERPRETATION',inference:inference?{provider:inference.provider,model:inference.model,usage:inference.usage,latency_ms:inference.latency_ms,cost_minor:null}:null,correction_of:b.correction_of??null,execution:'RECOMMENDATION_ONLY',created_at:new Date().toISOString()};
  return json(await store.transaction(async tx=>{if((await tx.get('objective'))?.version!==o.version)throw Error('OBJECTIVE_VERSION_CONFLICT');const old=await tx.get('decision:'+id);if(old){if(old.fingerprint!==fingerprint)throw Error('IDEMPOTENCY_CONFLICT');return old}await tx.put('decision:'+id,v);return v}));
 }
 return json({error:'NOT_FOUND'},404);
 }catch(e){const msg=err(e);return json({error:msg},msg.includes('CONFLICT')||msg==='DUPLICATE_RECEIPT'?409:400)}
}
