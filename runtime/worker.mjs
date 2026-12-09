import {DurableObject} from 'cloudflare:workers';
import {route} from './service.mjs';
export class EconomicState extends DurableObject {
 async fetch(request){return route(request,this.env,this.ctx.storage)}
}
export default {async fetch(request,env){
 // Private single-principal research runtime; tenant routing remains with existing Founder OS.
 if(!env.OWNER_TOKEN||!env.OUTCOME_TOKEN||env.OWNER_TOKEN===env.OUTCOME_TOKEN)return Response.json({error:'RUNTIME_NOT_CONFIGURED'},{status:503});
 return env.ECONOMIC_STATE.get(env.ECONOMIC_STATE.idFromName('founder-v1')).fetch(request);
}};
