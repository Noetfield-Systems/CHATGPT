// Deterministic principal-side decision kernel; claims must reference source excerpts.
export const factNames=['vendor','need','buyer','reciprocal','contract','settled'];
export const actions=['CLOSE','BUY_EVAL','PURSUE','DISCOVER','VERIFY','RECONCILE','RESPECT','REVIEW'];
const fail=(s)=>{throw new Error(s)};
export function str(v,n=500){if(typeof v!=='string'||!v.trim()||v.length>n)fail('INVALID_TEXT');return v.trim()}
export function objective(input,previous=null){
 if(!input||!['commercial','research','personal'].includes(input.mode))fail('INVALID_OBJECTIVE');
 if(input.expected_version!==(previous?.version??0))fail('OBJECTIVE_VERSION_CONFLICT');
 if(!Array.isArray(input.do_not_engage)||input.do_not_engage.length>200)fail('INVALID_RESTRICTIONS');
 return {version:(previous?.version??0)+1,principal:str(input.principal,100),mode:input.mode,goal:str(input.goal,3000),do_not_engage:[...new Set(input.do_not_engage.map(x=>str(x,200).toLowerCase()))],updated_at:new Date().toISOString()};
}
export function normalize(claims,transcript){
 str(transcript,32000);
 if(!Array.isArray(claims)||claims.length>24)fail('INVALID_CLAIMS');
 const facts={};const verified=[];
 for(const c of claims){
  if(!factNames.includes(c?.kind)||typeof c.quote!=='string'||c.quote.trim().length<8||c.quote.length>1500||!transcript.includes(c.quote))fail('UNSUPPORTED_QUOTE');
  // Model/owner claims are textual interpretations, not independently verified receipts.
  if(['contract','settled'].includes(c.kind))fail('OUTCOME_REQUIRES_ATTESTATION');
  facts[c.kind]=true;verified.push({kind:c.kind,quote:c.quote});
 }
 return {facts,claims:verified};
}
export function decide(f,o,counterparty){
 if(!o)fail('OBJECTIVE_REQUIRED');
 if(o.do_not_engage.includes(str(counterparty,200).toLowerCase()))return {classification:'RESTRICTED',direction:'UNKNOWN',action:'RESPECT',revenue:false};
 if(o.mode!=='commercial')return {classification:'NONCOMMERCIAL',direction:'NONE',action:'RESPECT',revenue:false};
 if(f.buyer)return {classification:'QUALIFIED_BUYER',direction:f.vendor?'BOTH':'INBOUND',action:'PURSUE',revenue:true};
 if(f.reciprocal)return {classification:'RECIPROCAL_PARTNERSHIP',direction:f.vendor?'OUTBOUND':'UNKNOWN',action:'DISCOVER',revenue:false};
 if(f.vendor&&f.need)return {classification:'PROCUREMENT',direction:'OUTBOUND',action:'BUY_EVAL',revenue:false};
 if(f.vendor)return {classification:'VENDOR_ONLY',direction:'OUTBOUND',action:'CLOSE',revenue:false};
 return {classification:'HYPOTHESIS',direction:'UNKNOWN',action:'DISCOVER',revenue:false};
}
export function validateOutcome(event,decision){
 if(!event||!['CONTRACTED','INVOICED','SETTLED','REFUNDED'].includes(event.type)||!decision)fail('INVALID_OUTCOME');
 if(!decision.revenue)fail('NOT_REVENUE_CASE');
 const ref=str(event.receipt,500),source=str(event.source,100);
 if(!Number.isSafeInteger(event.amount_minor)||event.amount_minor<0||!/^[A-Z]{3}$/.test(event.currency))fail('INVALID_AMOUNT');
 return {type:event.type,decision_id:decision.id,receipt:ref,source,amount_minor:event.amount_minor,currency:event.currency,verification:'AUTHORIZED_SOURCE_ATTESTATION_NOT_INDEPENDENT_READBACK'};
}
export function scenarioValue({inflow_minor,outflow_minor,loss_minor,opportunity_minor}){
 const v=[inflow_minor,outflow_minor,loss_minor,opportunity_minor];
 if(v.some(x=>x===null||x===undefined))return null;
 if(v.some(x=>!Number.isSafeInteger(x)||x<0))fail('INVALID_AMOUNT');
 const net=inflow_minor-outflow_minor-loss_minor-opportunity_minor;
 if(!Number.isSafeInteger(net))fail('AMOUNT_OVERFLOW');return net;
}
