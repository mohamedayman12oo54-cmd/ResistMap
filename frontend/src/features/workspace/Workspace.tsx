import {ReviewPanel,PasswordChange} from '../auth/Review'
import {api} from '../auth/api/authApi'
import {Lab,LabCard} from './Lab'
import { DocumentAssistant } from './DocumentAssistant'
import { BrainCircuit, Sparkles } from 'lucide-react'
import { AiLab } from './AiLab'
import labHero from '../../assets/lab/hero.webp'
import { useEffect, useState } from 'react'
import { Link, Navigate, useLocation, useNavigate, useOutletContext } from 'react-router-dom'
import { Activity, ArrowRight, ChartColumn, ChevronDown, Dna, FileText, Fingerprint, Home, Info, Layers, LogOut, Menu, Plus, Search, ShieldCheck, UserRound, UsersRound, X, Zap } from 'lucide-react'
import BrandLogo from '../public-site/components/BrandLogo'
import { signOut, type Session } from '../auth/api/authApi'
import { AuditLog, Profile } from './Account'
import { caseRoot, docs, entry, stamp, titles, type Store } from './model'
import { Cases } from './Cases'
import './workspace.css'
import './motion.css'
import {Classifier} from './Classifier'

const navigation=[
  [Home,'Dashboard','/dashboard'],[Layers,'Evidence Explorer','/evidence/sources'],[Dna,'Genome Explorer','/genome-explorer'],
  [Fingerprint,'Identity Investigation','/identity-investigation'],[Layers,'Research Cases',caseRoot],
  [BrainCircuit,'AI Research Lab','/ai-lab'],[ChartColumn,'Research Analytics','/research-analytics'],[Activity,'Audit Events','/audit-events']
] as const
const descriptions:Record<string,string>={
  '/account-profile':'View your account identity and platform capabilities.',
  '/ai-lab':'Explore approved AI models, investigate scientific evidence, and understand research predictions.',
  '/assistant':'Classify office text, review matching terms and save a note to a case.',
  '/dashboard':'Explore your workspace and recent activity.',
  [caseRoot]:'Organize documents, notes and team responsibilities.',
  '/audit-events':'View actions recorded for this workspace.'
}
type Context={session:Session;store:Store;version:number}
export function Workspace(){
 const location=useLocation()
 const ctx=useOutletContext<Context>()
 if(location.pathname==='/admin/requests'&&ctx.session.user.role!=='admin')return <Navigate to="/dashboard" replace/>
 return <WorkspacePage key={ctx.session.user.id+location.key+location.pathname+location.search} path={location.pathname} {...ctx}/>
}
function WorkspacePage({path,session,store,version}:Context & {path:string}){
  const navigate=useNavigate()
  const {search}=useLocation()
  const user=session.user
  const prefix=''
  const demo=false
  const [menu,setMenu]=useState(false)
  const [mobile,setMobile]=useState(false)
  const [busy,setBusy]=useState(false)
  const [error,setError]=useState('')
  const [query,setQuery]=useState('')
  const [filter,setFilter]=useState(()=>new URLSearchParams(search).get('category')||'All')
  useEffect(()=>{
    document.title=titles[path]+' | ResistMap'
    window.scrollTo(0,0)
    const close=(e:KeyboardEvent)=>{if(e.key==='Escape'){setMenu(false);setMobile(false)}}
    window.addEventListener('keydown',close)
    return ()=>window.removeEventListener('keydown',close)
  },[path])
  const params=new URLSearchParams(search)
  const id=params.get('id')??''
  const offset=Math.max(0,Math.min(1000000,Math.floor((Number(params.get('offset'))||0)/10)*10))
  async function save(next:Store,action:string,to:string){
    if(busy)return
    setBusy(true)
    next.log=[entry(action,'Saved to account.',user.username),...next.log].slice(0,100)
    try{await api('/workspace',session,{version,store:next});navigate(to)}
    catch(e){setError(String(e));setBusy(false)}
  }
  async function leave(){
    if(busy)return
    setBusy(true)
    try{if(session)await signOut(session);navigate('/login',{replace:true})}
    catch{setError('Could not confirm sign out. Please try again.');setBusy(false)}
  }
  const title=titles[path].split(' ')
  const last=title.pop()
  const group=path.split('/')[1]
  const isProfile=path==='/account-profile'
  const active=store.folders.filter(f=>!f.archived)
  const shown=active.filter(f=>filter==='All'||f.id===filter)
  const bucket=docs.filter(d=>filter==='All'||shown.some(f=>f.files.includes(d[0])))
  const detail=docs.find(d=>d[0]===id)
  const audit=store.log.find(e=>e.id===id)
  const target=(section:string)=>shown.length===1?caseRoot+'/'+section+'?case='+shown[0].id:caseRoot+'?view='+section
  const summary=[
    [FileText,'Documents',bucket.length,'/evidence/source-records'+(filter==='All'?'':'?case='+filter)],
    [UsersRound,'Team members',new Set(shown.flatMap(f=>f.members.map(m=>m.title))).size,target('members')],
    [Activity,'Notes',shown.reduce((n,f)=>n+f.notes.length,0),target('notes')],
    [Layers,'Research Cases',shown.length,caseRoot]
  ] as const
  const selection=<label className="sheet scope"><Layers/>Workspace<select value={filter} onChange={e=>setFilter(e.target.value)}><option value="All">All active cases</option>{active.map(f=><option key={f.id} value={f.id}>{f.title}</option>)}</select></label>
  const cases=<section className="sheet"><h2><Layers/>Research Cases</h2>
    <p>Active cases saved to your account.</p>
    {shown.map(f=><Link key={f.id} className="list-link" to={prefix+caseRoot+'/overview?case='+f.id}><span>{f.title}<small>{stamp(f.date)} · {f.notes.length} {f.notes.length===1?'note':'notes'}</small></span><ArrowRight/></Link>)}
    {!shown.length && <p>No active cases.</p>}</section>
  function content(){
    if(path==='/ai-lab')return <AiLab folders={active}/>
    if(group==='ai-lab')return <Lab path={path} folders={active}/>
    if(path==='/assistant')return <><Classifier folders={active} busy={busy} onSave={(id,text)=>{
      const note=entry('Document classification',text,user.username)
      const folders=store.folders.map(f=>f.id===id?{...f,date:note.date,notes:[note,...f.notes]}:f)
      void save({...store,folders},'Classification saved',caseRoot+'/notes?case='+id)
    }}/><DocumentAssistant prefix={prefix}/></>
    if(path==='/admin/requests')return <ReviewPanel session={session}/>
    if(isProfile)return <><Profile user={user} demo={false}/><PasswordChange session={session}/></>
    if(group==='research-cases')return <Cases {...{path,store,save,prefix,params}} user={user.username}/>
    if(path==='/dashboard')return <>
      <LabCard/>
      {selection}
      <div className="metrics">{summary.map(([Icon,label,num,to])=><Link to={prefix+to} className="sheet metric" key={label}><Icon/><span>{label}<strong>{num}</strong></span></Link>)}</div>
      <div className="two">{cases}<div className="stack">
        <section className="sheet shortcuts"><h2><Zap/>Quick Actions</h2><Link className="primary" to={prefix+'/assistant'}><Sparkles/>Classify a document<ArrowRight/></Link>
          <Link className="primary" to={prefix+'/evidence/sources'}><Search/>Browse documents<ArrowRight/></Link>
          <Link className="primary" to={prefix+'/account-profile'}><UserRound/>Account profile<ArrowRight/></Link>
          <Link className="primary" to={prefix+caseRoot+'/new'}><Plus/>Create Research Case<ArrowRight/></Link>
        </section><section className="sheet"><h2><ShieldCheck/>Workspace scope</h2><p>Sample documents. Changes are saved to your account.</p></section>
      </div></div></>
    if(group==='audit-events'){
      if(!demo && user.role==='admin')return <AuditLog offset={offset} selected={id}/>
      return <section className="sheet"><h2><Activity/>Account activity</h2><p>Browser history for this workspace. Server audit records require administrator access.</p>
      {id?<><h3>{audit?.title??'Event not found'}</h3>{audit&&<p>{audit.by} · {new Date(audit.date).toLocaleString()} · {audit.text}</p>}<Link to={prefix+'/audit-events'}>Back to activity</Link></>:store.log.map(e=><Link key={e.id} className="list-link" to={prefix+'/audit-events/detail?id='+e.id}>{e.title}<small>{stamp(e.date)}</small></Link>)}</section>
    }
    if(group==='evidence'&&!path.includes('ast-observations')){
      const scope=params.get('case')
      const library=scope?docs.filter(d=>active.find(f=>f.id===scope)?.files.includes(d[0])):docs
      const matches=library.filter(d=>d.join(' ').toLowerCase().includes(query.trim().toLowerCase())&&(filter==='All'||filter===d[2]))
      return <section className="sheet"><h2><FileText/>Sample document library</h2>
        <div className="actions">{['sources','source-releases','source-records'].map(s=><Link key={s} className="minor" to={prefix+'/evidence/'+s}>{titles['/evidence/'+s]}</Link>)}</div>
        {path.endsWith('/detail')?<>{detail?<><h3>{detail[1]}</h3><p>{detail[0]} · {detail[2]}</p><p>{detail[3]}</p></>:<p>Select a document to view its details.</p>}<Link to={prefix+'/evidence/source-records'}>All records</Link></>:<>
        <div className="actions"><input aria-label="Find document" placeholder="Search documents" type="search" value={query} onChange={e=>setQuery(e.target.value)}/><select aria-label="Category" value={filter} onChange={e=>setFilter(e.target.value)}>{['All','Training','Operations','Editorial'].map(c=><option key={c}>{c}</option>)}</select></div>
        {scope&&<Link to={prefix+'/evidence/source-records'}>Clear case filter</Link>}
        {path.endsWith('/sources')?[...new Set(matches.map(d=>d[2]))].map(category=>
          <Link className="list-link" key={category} to={prefix+'/evidence/source-releases?category='+category}>
            <span>{category}<small>{matches.filter(d=>d[2]===category).length} documents</small></span><ArrowRight/>
          </Link>):path.endsWith('/source-releases')?[...new Set(matches.map(d=>d[2]))].map(category=>
          <Link className="list-link" key={category} to={prefix+'/evidence/source-records?category='+category}>
            <span>{category} · Edition 1<small>Local sample collection</small></span><ArrowRight/>
          </Link>):matches.map(d=><Link className="list-link" key={d[0]} to={prefix+'/evidence/source-records/detail?id='+d[0]}><span>{d[1]}<small>{d[0]} · {d[2]}</small></span><ArrowRight/></Link>)}
        {!matches.length&&<p>No results. Try another search.</p>}</>}
      </section>
    }
    if(group==='research-analytics'&&!path.includes('ast-distribution'))return <>{selection}<section className="sheet"><h2><ChartColumn/>Workspace activity</h2><p>Local document counts by case</p>
      {shown.map(f=><div key={f.id} className="bar">{f.title} · {f.files.length} documents<progress max={docs.length} value={f.files.length}/></div>)}
      {!shown.length&&<p>No active cases.</p>}
      <Link className="minor" to={prefix+'/research-analytics/data-quality'}>Documentation coverage</Link>
      {path.endsWith('data-quality')&&<p>{shown.filter(f=>f.notes.length).length} of {shown.length} cases contain notes.</p>}</section></>
    return <section className="sheet"><h2><Info/>Unavailable in this workspace</h2><p>Only administrative examples are provided here. No biological records or analysis results are loaded.</p><Link className="primary" to={prefix+'/dashboard'}>Return to dashboard</Link></section>
  }
  return <div className="rw">
    <header className="sheet mast">
      <button className="hamburger" aria-label="Toggle navigation" aria-expanded={mobile} onClick={()=>setMobile(!mobile)}>{mobile?<X/>:<Menu/>}</button>
      <Link to={prefix+'/dashboard'}><BrandLogo/></Link><span>AMR Research Workspace</span>
      <button className="user-chip" aria-label={user.username+" account menu"} aria-expanded={menu} onClick={()=>setMenu(!menu)}><UserRound/><span>{user.username}</span><ChevronDown/></button>
      {menu && <nav className="sheet pop"><Link to={prefix+'/account-profile'}>Account profile</Link><Link to={demo?"/onboarding/1?mode=demo":"/onboarding/1"}>Guided tour</Link><Link to="/account-help">Account help</Link><button disabled={busy} onClick={leave}>{demo?'Exit demo':'Sign Out'}</button></nav>}
    </header>
    <aside className={'sheet rail'+(mobile?' open':'')}>
      {user.role==='admin'&&<Link to="/admin/requests"><UsersRound/>Access Requests</Link>}
      {navigation.map(([Icon,label,url])=><Link key={url} aria-current={group===url.split('/')[1]?'page':undefined} to={prefix+url}><Icon/>{label==='Audit Events'&&(demo||user.role!=='admin')?'Account activity':label}</Link>)}
      <button className="minor" onClick={leave} disabled={busy} aria-label={demo?'Exit demo':'Sign Out'}><LogOut/>{demo?'Exit demo':'Sign Out'}</button>
    </aside>
    <main tabIndex={0} aria-label="Workspace content" className={path==='/dashboard'?'dash-main':undefined}>
      {error && <p role="alert">{error}</p>}
      {path==='/ai-lab'?<div className="hero-band lab-hero">
        <img src={labHero} alt=""/>
        <div className="crumb"><Layers/>Research workspace <span>/</span> {titles[path]}</div>
        <h1>{title.join(' ')} <em>{last}</em></h1>
        <p>{descriptions[path]}</p>
        <span className="mode"><Info/>Design preview — no live data</span>
      </div>:<div className={'hero-band '+(isProfile?'person':group==='dashboard'?'overview':path.includes('/notes')?'notebook':'folder')}>
        <div className="crumb"><Search/>Research workspace <span>/</span> {titles[path]}</div>
        <h1>{title.join(' ')} <em>{last}</em></h1>
        <p>{descriptions[path]??'Review your workspace and manage your records.'}</p>
        <span className="mode"><Info/>{demo?'Demo · sample data':isProfile?'Signed-in account':group==='audit-events'&&user.role==='admin'?'Administrator':'Private workspace'}</span>
      </div>}
      {content()}
      <footer className="sheet"><Info/> Research use only <b>•</b> Authorized resources <b>•</b> No clinical recommendations</footer>
    </main>
  </div>
}
