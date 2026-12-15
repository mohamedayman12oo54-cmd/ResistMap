import type {CoreSession} from '../auth/api/authApi'

export type Cls='S'|'I'|'R'
export type Capabilities={ml:'disabled'|'unavailable'|'available';data_mode:string}
export type Model={id:string;model_key:string;version:string;feature_columns:string[];limitations:string[];status:string;target_antibiotic:string;evaluation_status:string}
export type CaseRow={id:string;title:string;status:string;purpose:string;version:number}
export type Prediction={id:string;case_id:string;model_version_id:string;predicted_class:Cls;scores:Record<Cls,number>|null;limitations:string[];created_at:string;target_antibiotic:string;input_origin:string}
export type Page<T>={items:T[];has_more:boolean;limit:number;offset:number}

export class ApiFailure extends Error{
  status:number;code:string
  constructor(status:number,code:string,message:string){super(message);this.status=status;this.code=code}
}
const BASE='/api/v1'
const messages:Record<number,string>={
  401:'Your session has expired. Please sign in again.',
  403:'You do not have permission to do this.',
  404:'This case or model is not available to you.',
  412:'The case changed since it was loaded. Review it and try again.',
  428:'The case version is missing. Reload the case and try again.',
  429:'Too many requests. Please wait a moment.',
}
async function call<T>(path:string,init:{method?:string;body?:unknown;csrf?:string;ifMatch?:string;signal?:AbortSignal;timeout?:number}={}):Promise<{data:T;etag:string|null}>{
  const headers:Record<string,string>={Accept:'application/json'}
  if(init.body!==undefined)headers['Content-Type']='application/json'
  if(init.csrf)headers['X-CSRF-Token']=init.csrf
  if(init.ifMatch)headers['If-Match']=init.ifMatch
  let r:Response
  try{
    r=await fetch(BASE+path,{method:init.method??'GET',headers,credentials:'include',cache:'no-store',
      body:init.body===undefined?undefined:JSON.stringify(init.body),
      signal:AbortSignal.any([AbortSignal.timeout(init.timeout??30000),...(init.signal?[init.signal]:[])])})
  }catch{throw new ApiFailure(0,'NETWORK','Unable to reach ResistMap. Check the backend is running.')}
  if(r.status===401&&typeof window!=='undefined')window.dispatchEvent(new Event('rm-expired'))
  const json=(r.headers.get('content-type')??'').includes('application/json')?await r.json().catch(()=>null):null
  if(!r.ok){
    const code=typeof json?.code==='string'?json.code:'ERROR'
    const text=r.status===422&&code==='INSUFFICIENT_INPUT'?'Select at least one antibiotic result.'
      :r.status===503?(code==='FEATURE_DISABLED'?'Prediction is disabled on this server.':'The prediction service is unavailable right now.')
      :messages[r.status]??'Request failed.'
    throw new ApiFailure(r.status,code,text)
  }
  return {data:json as T,etag:r.headers.get('etag')}
}
export const getCapabilities=(s?:AbortSignal)=>call<Capabilities>('/capabilities',{signal:s,timeout:75000}).then(r=>r.data)
export const getModels=(s?:AbortSignal)=>call<Page<Model>>('/models?limit=10',{signal:s,timeout:75000}).then(r=>r.data.items)
export const listCases=(s?:AbortSignal)=>call<Page<CaseRow>>('/cases?limit=100',{signal:s}).then(r=>r.data.items)
export const getCase=(id:string,s?:AbortSignal)=>call<CaseRow>('/cases/'+id,{signal:s})
export const createCase=(session:CoreSession,title:string)=>
  call<CaseRow>('/cases',{method:'POST',csrf:session.csrf_token,body:{title,question:'Ceftazidime susceptibility from other antibiotic results',purpose:'engineering_demo'}})
export const listPredictions=(id:string,s?:AbortSignal)=>call<Page<Prediction>>('/cases/'+id+'/predictions?limit=50',{signal:s}).then(r=>r.data.items)
export const predictionPage=(id:string,limit=20,offset=0,s?:AbortSignal)=>call<Page<Prediction>>('/cases/'+id+'/predictions?limit='+limit+'&offset='+offset,{signal:s}).then(r=>r.data)
export const predict=(session:CoreSession,id:string,etag:string,modelId:string,features:Record<string,Cls>)=>
  call<Prediction>('/cases/'+id+'/predictions',{method:'POST',csrf:session.csrf_token,ifMatch:etag,
    body:{model_version_id:modelId,input_origin:'user_asserted',features}})
