import {useEffect,useState} from 'react'

import {Link,useLocation,useNavigate} from 'react-router-dom'

import {Activity,BrainCircuit,FileText,Layers,Plus,RefreshCw} from 'lucide-react'

import {api,type CoreSession} from '../auth/api/authApi'
import {DataDetails as Details,DataTable as Table} from './DataPresentation'



type Row=Record<string,unknown>

type Page={items:Row[];has_more:boolean}

type Case=Row&{id:string;title:string;question:string;status:string;version:number}

const purpose='purpose=engineering_demo'


function useRead<T>(path:string){

 const [state,setState]=useState<{key:string;data?:T;error?:string}>()

 const [attempt,setAttempt]=useState(0)

 const key=path+'#'+attempt

 useEffect(()=>{const c=new AbortController();if(path)api<T>(path,undefined,undefined,c.signal).then(data=>{if(!c.signal.aborted)setState({key,data})}).catch(e=>{if(!c.signal.aborted)setState({key,error:e instanceof Error?e.message:'Unable to load data.'})});return()=>c.abort()},[path,key])

 const data=state?.key===key?state.data:undefined

 const error=state?.key===key?state.error:''

 const message=error?<p role="alert">{error} <button className="minor" onClick={()=>setAttempt(v=>v+1)}>Retry</button></p>:path&&!data?<p role="status">Loading…</p>:null

 return {data,message,refresh:()=>setAttempt(v=>v+1)}

}

export function CoreDashboard(){

 const cases=useRead<Page>('/cases?limit=100')

 const sources=useRead<Page>('/sources?'+purpose+'&limit=100')

 const releases=useRead<Page>('/releases?'+purpose+'&limit=100')

 const caps=useRead<Row>('/capabilities')

 return <>{cases.message}{sources.message}{releases.message}<div className="metrics">

 {[[Layers,'Research cases',cases.data?.items.length,'/research-cases'],[FileText,'Evidence sources',sources.data?.items.length,'/evidence/sources'],[Activity,'Source releases',releases.data?.items.length,'/evidence/source-releases'],[BrainCircuit,'AI Research Lab',caps.data?.ml,'/ai-lab']].map(([Icon,label,value,url])=>{const I=Icon as typeof Layers;return <Link className="sheet metric" key={String(url)} to={String(url)}><I/><span>{String(label)}<strong>{value===undefined?'—':String(value)}</strong></span></Link>})}

 </div><div className="two"><section className="sheet"><h2><Layers/>Research Cases</h2><p>Cases available to your signed-in account.</p>{cases.data?.items.map(row=><Link className="list-link" key={String(row.id)} to={'/research-cases/overview?case='+row.id}><span>{String(row.title)}<small>{String(row.status)}</small></span><span>Open →</span></Link>)}{cases.data&&!cases.data.items.length&&<p>No cases yet. Create your first research case.</p>}<Link className="primary" to="/research-cases/new"><Plus/>Create Research Case</Link></section><section className="sheet shortcuts"><h2><BrainCircuit/>Your Research Workspace</h2><Link to="/ai-lab">Open AI Research Lab →</Link><Link to="/evidence/source-records">Explore source records →</Link><Link to="/research-analytics">View research analytics →</Link><Link to="/account-profile">View account and capabilities →</Link></section></div>{caps.message}</>

}



async function write(path:string,session:CoreSession,body:unknown,method='POST',version?:number){

 const response=await fetch('/api/v1'+path,{method,credentials:'include',headers:{'Content-Type':'application/json','X-CSRF-Token':session.csrf_token,...(version?{'If-Match':'"'+version+'"'}:{})},body:JSON.stringify(body),signal:AbortSignal.timeout(15000)})

 if(response.status===401)window.dispatchEvent(new Event('rm-expired'))

 if(response.status===204)return null

 if(!response.headers.get('content-type')?.includes('application/json'))throw Error('The service returned an invalid response.')

 const result=await response.json()

 if(!response.ok)throw Error(response.status===412?'This case changed. Reload it before saving.':result.message??'Unable to save.')

 return result

}

export function CoreCases({session,path}:{session:CoreSession;path:string}){

 const {search}=useLocation();const navigate=useNavigate()

 const id=new URLSearchParams(search).get('case')??''

 const section=path.split('/')[2]??''

 const list=useRead<Page>('/cases?limit=100')

 const detail=useRead<Case>(id?'/cases/'+encodeURIComponent(id):'')

 const [title,setTitle]=useState<string>();const [question,setQuestion]=useState<string>()

 const [text,setText]=useState('');const [error,setError]=useState('');const [busy,setBusy]=useState(false)

 const readSections=['evidence','members','eligibility','comparison','notes','disputes','reports']

 const extra=useRead<Row>(id&&readSections.includes(section)?'/cases/'+encodeURIComponent(id)+'/'+section:'')

 async function save(archive=false){setBusy(true);setError('');try{

  if(section==='notes')await write('/cases/'+id+'/notes',session,{note_type:'comment',body:text,claimed_capacity:null,comparability:null,uncertainty:null,case_evidence_ids:[],supersedes_id:null},'POST',detail.data?.version)

  else if(section==='new'){const created=await write('/cases',session,{title:title??'',question:question??'',purpose:'engineering_demo'});navigate('/research-cases/overview?case='+created.id);return}

  else await write('/cases/'+id,session,archive?{status:'archived'}:{title:title??detail.data?.title,question:question??detail.data?.question},'PATCH',detail.data?.version)

  detail.refresh();extra.refresh();list.refresh();setText('');if(section==='edit'||archive)navigate('/research-cases/overview?case='+id)

 }catch(e){setError(e instanceof Error?e.message:'Unable to save.')}finally{setBusy(false)}}

 if(section==='new'||section==='edit')return <section className="sheet"><h2>{section==='new'?'Create Research Case':'Edit Research Case'}</h2>{detail.message}{error&&<p role="alert">{error}</p>}<form onSubmit={e=>{e.preventDefault();void save()}}><label>Title<input required maxLength={200} value={title??detail.data?.title??''} onChange={e=>setTitle(e.target.value)}/></label><label>Research question<textarea required maxLength={4000} value={question??detail.data?.question??''} onChange={e=>setQuestion(e.target.value)}/></label><button className="primary" disabled={busy||section==='edit'&&!detail.data}>{busy?'Saving…':'Save case'}</button><Link to="/research-cases">Cancel</Link></form></section>

 if(!id)return <section className="sheet"><h2>Research Cases</h2>{list.message}<Link className="primary" to="/research-cases/new"><Plus/>Create Research Case</Link>{list.data?.items.map(row=><Link className="list-link" key={String(row.id)} to={'/research-cases/overview?case='+row.id}><span>{String(row.title)}<small>{String(row.status)}</small></span><span>Open →</span></Link>)}{list.data&&!list.data.items.length&&<p className="empty-state">No cases yet.</p>}</section>

 return <><nav className="sheet tabs" aria-label="Case sections">{['overview',...readSections].map(s=><Link key={s} aria-current={section===s?'page':undefined} to={'/research-cases/'+s+'?case='+id}>{s.replaceAll('_',' ')}</Link>)}</nav><section className="sheet core-data"><h2>{detail.data?.title??'Research Case'}</h2>{detail.message}{extra.message}{error&&<p role="alert">{error}</p>}{detail.data&&(section==='overview'||section==='archive'||!readSections.includes(section))&&<><Details row={detail.data}/><div className="actions"><Link className="minor" to={'/research-cases/edit?case='+id}>Edit case</Link><Link className="minor" to={'/ai-lab/new?case='+encodeURIComponent(id)}>Run prediction</Link>{detail.data.status==='draft'&&<button className="minor" disabled={busy} onClick={()=>{if(window.confirm('Archive this research case?'))void save(true)}}>Archive case</button>}</div></>}{extra.data&&(Array.isArray(extra.data.items)?<Table items={extra.data.items as Row[]}/>:<Details row={extra.data}/>)}{section==='notes'&&detail.data?.status==='draft'&&<form onSubmit={e=>{e.preventDefault();void save()}}><label>Add a comment<textarea required maxLength={8000} value={text} onChange={e=>setText(e.target.value)}/></label><button className="primary" disabled={busy||!text.trim()}>{busy?'Saving…':'Save comment'}</button></form>}<Link to="/research-cases">Back to cases</Link></section></>

}




function releaseName(row:Row){
 const key=String(row.snapshot_key??row.provider_release??row.id)
 const category=key.startsWith('ast')?'AST observations':key.startsWith('genome')?'Genome metadata':key.startsWith('crosswalk')?'Identifier mapping':'Evidence release'
 return category+' · '+key
}

export function CoreData({session,path}:{session:CoreSession;path:string}){

 const {search}=useLocation();const query=new URLSearchParams(search)

 const releases=useRead<Page>('/releases?'+purpose+'&limit=100')

 const [selectedRelease,setRelease]=useState('');const release=selectedRelease||String(releases.data?.items[0]?.id??'');const [offset,setOffset]=useState(0)

 const [namespace,setNamespace]=useState('');const [raw,setRaw]=useState('')

 const [find,setFind]=useState('');const [anchor,setAnchor]=useState('')

 const [investigation,setInvestigation]=useState<Row>();const [busy,setBusy]=useState(false);const [error,setError]=useState('')

 const analytic=path.startsWith('/research-analytics')

 const identity=path.startsWith('/identity-investigation')

 let endpoint=''

 if(path==='/evidence/sources')endpoint='/sources?'+purpose

 else if(path==='/evidence/source-releases')endpoint='/releases?'+purpose

 else if(path==='/evidence/source-records/detail'&&query.get('id'))endpoint='/records/'+encodeURIComponent(query.get('id')!)+'?'+purpose

 else if(release){const scope=purpose+'&release_id='+encodeURIComponent(release)

  if(identity&&find)endpoint='/identifiers?'+scope+find

  else if(analytic)endpoint=(path.endsWith('ast-distribution')?'/analytics/ast-distribution?'+scope+'&group_by=phenotype_raw':path.endsWith('data-quality')?'/analytics/quality-distribution?'+scope:'/analytics/overview?'+scope)

  else if(path.startsWith('/genome-explorer'))endpoint='/genomes?'+scope

  else if(path.startsWith('/evidence/ast-observations'))endpoint='/ast-observations?'+scope

  else if(path.startsWith('/evidence/source-records'))endpoint='/records?'+scope

 }

 const pageable=endpoint&&!endpoint.startsWith('/analytics/')&&!endpoint.startsWith('/records/')

 const result=useRead<Row>(endpoint+(pageable?'&limit=20&offset='+offset:''))

 const needScope=!['/evidence/sources','/evidence/source-releases','/evidence/source-records/detail'].includes(path)

 async function investigate(){setBusy(true);setError('');try{setInvestigation(await api<Row>('/identity-investigations?'+purpose,session,{anchor_record_id:anchor,scope_snapshot_ids:[release]}))}catch(e){setError(e instanceof Error?e.message:'Investigation failed.')}finally{setBusy(false)}}

 return <section className="sheet core-data"><h2>{identity?'Identity Investigation':analytic?'Research Analytics':path.startsWith('/genome')?'Genome Explorer':'Evidence Explorer'}</h2>

 <nav className="actions">{(analytic?[['Overview','/research-analytics'],['AST distribution','/research-analytics/ast-distribution'],['Data quality','/research-analytics/data-quality']]:[['Sources','/evidence/sources'],['Releases','/evidence/source-releases'],['Records','/evidence/source-records'],['AST observations','/evidence/ast-observations']]).map(([label,to])=><Link key={to} className="minor" to={to}>{label}</Link>)}</nav>

 {needScope&&<>{releases.message}<label className="scope">Evidence release<select value={release} onChange={e=>{setRelease(e.target.value);setOffset(0);setInvestigation(undefined)}}><option value="">Select a release</option>{releases.data?.items.map(r=><option key={String(r.id)} value={String(r.id)}>{releaseName(r)}</option>)}</select></label>{releases.data&&!releases.data.items.length&&<p className="empty-state">No authorized releases are available to your account.</p>}</>}

 {identity&&release&&<><form onSubmit={e=>{e.preventDefault();setOffset(0);setFind('&namespace='+encodeURIComponent(namespace)+'&raw_value='+encodeURIComponent(raw))}}><label>Identifier namespace<input required value={namespace} onChange={e=>setNamespace(e.target.value)}/></label><label>Identifier value<input required value={raw} onChange={e=>setRaw(e.target.value)}/></label><button className="primary">Search identifiers</button></form><details><summary>Investigate a source record</summary><form onSubmit={e=>{e.preventDefault();void investigate()}}><label>Source record ID<input required pattern="[0-9a-fA-F-]{36}" value={anchor} onChange={e=>setAnchor(e.target.value)}/></label><button className="primary" disabled={busy}>{busy?'Investigating…':'Run investigation'}</button></form></details></>}

 {result.message}{error&&<p role="alert">{error}</p>}{result.data&&(Array.isArray(result.data.items)?<Table items={result.data.items as Row[]} recordLinks={endpoint.startsWith('/records?')}/>:<Details row={result.data}/>)}{investigation&&<Details row={investigation}/>}

 {pageable&&result.data&&<div className="actions"><button className="minor" disabled={!offset} onClick={()=>setOffset(v=>Math.max(0,v-20))}>Previous</button><span>Page {offset/20+1}</span><button className="minor" disabled={!result.data.has_more} onClick={()=>setOffset(v=>v+20)}>Next</button><button className="minor" onClick={result.refresh}><RefreshCw/>Refresh</button></div>}

 </section>

}

