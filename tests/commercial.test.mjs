import test from 'node:test';import assert from 'node:assert/strict';import {analyzeCommercial,validate,summarizeCommercial} from '../runtime/commercial.mjs';
const m=[{id:'m1',speaker:'COUNTERPARTY',text:'We sell staffing. We need your AI integration.'}];
const raw={transactions:[{kind:'VENDOR_SOLICITATION',evidence:[{message_id:'m1',quote:'We sell staffing.'}]},{kind:'BUYER_REQUEST',evidence:[{message_id:'m1',quote:'We need your AI integration.'}]}]};
test('mixed proposal directions are distinct',async()=>{const r=await analyzeCommercial(m,async()=>({response:JSON.stringify(raw)}));assert.equal(r.status,'SOURCE_SPANS_VALIDATED');assert.equal(summarizeCommercial(r).classification,'MIXED_COMMERCIAL_REVIEW');assert.deepEqual(r.transactions.map(t=>t.proposed_direction),['OUTBOUND_IF_PURCHASED','INBOUND_POSSIBLE']);assert.equal(r.actual_cash,null)});
test('fabricated quote rejected',()=>assert.throws(()=>validate(m,{transactions:[{kind:'BUYER_REQUEST',evidence:[{message_id:'m1',quote:'invented'}]}]})));
test('principal speech cannot be buyer evidence',()=>assert.throws(()=>validate([{...m[0],speaker:'PRINCIPAL'}],raw)));
test('unavailable model never invents result',async()=>assert.equal((await analyzeCommercial(m,async()=>{throw Error('timeout')})).status,'MODEL_UNAVAILABLE_OR_INVALID'));
test('contract or settlement labels forbidden',()=>assert.throws(()=>validate(m,{transactions:[{kind:'SETTLED',evidence:[{message_id:'m1',quote:'We sell staffing.'}]}]})));
test('no offers preserves uncertainty',async()=>assert.equal((await analyzeCommercial(m,async()=>({response:{transactions:[]}}))).status,'NO_SUPPORTED_TRANSACTION'));

test('OpenAI compatible envelope is parsed',async()=>{const r=await analyzeCommercial(m,async()=>({choices:[{message:{content:JSON.stringify(raw)}}]}));assert.equal(r.status,'SOURCE_SPANS_VALIDATED')});
test('fenced provider output is parsed without relaxing evidence requirements',async()=>{const r=await analyzeCommercial(m,async()=>({response:'Here is the answer:\n\x60\x60\x60json\n'+JSON.stringify(raw)+'\n\x60\x60\x60'}));assert.equal(r.status,'SOURCE_SPANS_VALIDATED')});
test('failure type separates inference and output contract',async()=>{assert.equal((await analyzeCommercial(m,async()=>({response:'bad'}))).failure_kind,'OUTPUT_SHAPE_INVALID');assert.equal((await analyzeCommercial(m,async()=>{throw Error('timeout')})).failure_kind,'INFERENCE_FAILED')});

test('existing consumer role and direction fields preserved',()=>{const r=validate(m,raw);assert.equal(r[0].role,r[0].kind);assert.equal(r[0].proposed_principal_cash_direction,r[0].proposed_direction)});

test('select server-generated source spans without transcribing text',async()=>{const r=await analyzeCommercial(m,async()=>({response:{transactions:[{kind:'VENDOR_SOLICITATION',evidence_ids:['s0']},{kind:'BUYER_REQUEST',evidence_ids:['s1']}]}}));assert.equal(r.status,'SOURCE_SPANS_VALIDATED');assert.equal(r.transactions[1].evidence[0].quote,'We need your AI integration');assert.equal(r.transactions[1].role,'BUYER_REQUEST')});
test('unknown source ID rejected',()=>assert.throws(()=>validate(m,{transactions:[{kind:'BUYER_REQUEST',evidence_ids:['s999']}]})));
