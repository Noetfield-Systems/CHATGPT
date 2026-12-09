import test from 'node:test';
import assert from 'node:assert/strict';
import {route} from '../runtime/service.mjs';
import {scenarioValue} from '../runtime/kernel.mjs';
class MemoryStore{data=new Map();async get(k){return this.data.get(k)}async put(k,v){this.data.set(k,v)}async transaction(fn){return fn(this)}}
const env={OWNER_TOKEN:'owner-test',OUTCOME_TOKEN:'outcome-test',DEEPSEEK_API_KEY:'mock-key',DEEPSEEK_MODEL:'mock-model'};
const s=new MemoryStore();
async function call(path,method='GET',body,token='owner-test',fetcher){const res=await route(new Request('https://local.test'+path,{method,headers:{authorization:'Bearer '+token,'content-type':'application/json'},body:body===undefined?undefined:JSON.stringify(body)}),env,s,fetcher);return {status:res.status,data:await res.json()}}
const vendor='We offer development services for $27/hour. We do not outsource our projects.';
const buyer='We need your AI engineering service. Please provide a fixed-price quote.';
test('private objective, durable decision, correction and outcome journey',async()=>{
 assert.equal((await call('/objective','GET',undefined,'wrong')).status,401);
 assert.equal((await call('/objective','PUT',{expected_version:0,principal:'Noetfield',mode:'commercial',goal:'Collect lawful revenue',do_not_engage:[]})).status,200);
 const v={id:'v1',objective_version:1,counterparty:'Vendor',transcript:vendor,claims:[{kind:'vendor',quote:'We offer development services for $27/hour.'}]};
 let r=await call('/evaluate','POST',v);assert.equal(r.data.classification,'VENDOR_ONLY');assert.equal(r.data.action,'CLOSE');assert.equal(r.data.revenue,false);
 assert.deepEqual((await call('/evaluate','POST',v)).data,r.data);
 assert.equal((await call('/evaluate','POST',{...v,transcript:vendor+' new'})).status,409);
 assert.equal((await call('/evaluate','POST',{...v,id:'bad',claims:[{kind:'buyer',quote:'invented customer purchase'}]})).status,400);
 assert.equal((await call('/evaluate','POST',{...v,id:'fake',claims:[{kind:'settled',quote:vendor}]})).status,400);
 const b={id:'b1',objective_version:1,counterparty:'Buyer',transcript:buyer,claims:[{kind:'buyer',quote:buyer}]};
 r=await call('/evaluate','POST',b);assert.equal(r.data.action,'PURSUE');assert.equal(r.data.revenue,true);
 assert.equal((await call('/decisions/b1')).data.classification,'QUALIFIED_BUYER');
 const receipt={idempotency_key:'p1',decision_id:'b1',type:'SETTLED',receipt:'sandbox-receipt-1',source:'test-payable',amount_minor:1000,currency:'CAD'};
 assert.equal((await call('/outcomes','POST',receipt)).status,403);
 assert.equal((await call('/outcomes','POST',{...receipt,decision_id:'v1'},'outcome-test')).status,400);
 r=await call('/outcomes','POST',receipt,'outcome-test');assert.equal(r.data.event.verification,'AUTHORIZED_SOURCE_ATTESTATION_NOT_INDEPENDENT_READBACK');
 assert.deepEqual((await call('/outcomes','POST',receipt,'outcome-test')).data,r.data);
 assert.equal((await call('/outcomes','POST',{...receipt,amount_minor:2000},'outcome-test')).status,409);
 assert.equal((await call('/outcomes','POST',{...receipt,idempotency_key:'p2'},'outcome-test')).status,409);
 assert.equal((await call('/outcomes/p1')).data.event.amount_minor,1000);
 assert.equal((await call('/objective','PUT',{expected_version:1,principal:'Noetfield',mode:'commercial',goal:'Collect lawful revenue',do_not_engage:['Vendor']})).status,200);
 assert.equal((await call('/evaluate','POST',{...v,id:'stale'})).status,409);
 r=await call('/evaluate','POST',{...v,id:'v2',objective_version:2,correction_of:'v1',provider:'deepseek'},'owner-test',()=>{throw Error('should not call')});assert.equal(r.data.classification,'RESTRICTED');assert.equal(r.data.correction_of,'v1');
});
test('provider adapter with stub transport, no fabricated network results',async()=>{
 const b={id:'remote',objective_version:2,counterparty:'New buyer',transcript:buyer,provider:'deepseek'};
 let r=await call('/evaluate','POST',b,'owner-test',async(url,opts)=>{assert.equal(url,'https://api.deepseek.com/chat/completions');assert.equal(opts.headers.authorization,'Bearer mock-key');const body=JSON.parse(opts.body);assert.deepEqual(body.thinking,{type:'disabled'});assert.deepEqual(body.response_format,{type:'json_object'});return Response.json({model:'mock-model',choices:[{message:{content:JSON.stringify({claims:[{kind:'buyer',quote:buyer}]})}}]})});
 assert.equal(r.data.classification,'QUALIFIED_BUYER');assert.equal(r.data.inference.model,'mock-model');
 r=await call('/evaluate','POST',{...b,id:'402'},'owner-test',async()=>new Response('',{status:402}));assert.equal(r.status,503);assert.equal(r.data.decision,null);
 r=await call('/evaluate','POST',{...b,id:'invalid'},'owner-test',async()=>Response.json({choices:[{message:{content:'no json'}}]}));assert.equal(r.status,503);
});
test('net economics unknown stays unknown',()=>{assert.equal(scenarioValue({inflow_minor:100,outflow_minor:30,loss_minor:5,opportunity_minor:10}),55);assert.equal(scenarioValue({inflow_minor:100,outflow_minor:null}),null)});
