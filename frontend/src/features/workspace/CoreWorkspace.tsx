import {useEffect,useState} from 'react'
import {Link,useLocation,useNavigate} from 'react-router-dom'
import {Activity,BrainCircuit,ChartColumn,ChevronDown,Dna,FileText,Fingerprint,Home,Info,Layers,LogOut,Menu,UserRound,X} from 'lucide-react'
import BrandLogo from '../public-site/components/BrandLogo'
import {signOut,type CoreSession} from '../auth/api/authApi'
import {Profile,AuditLog} from './Account'
import {AILabWorkspace} from '../prediction/AILabWorkspace'
import {CoreData,CoreCases,CoreDashboard} from './CorePages'
import {titles} from './model'
import hero from '../../assets/lab/hero.webp'
import './workspace.css'
import './motion.css'
import './ai-lab.css'
import './core-workspace.css'

const navigation=[
 [Home,'Dashboard','/dashboard'],[Layers,'Evidence Explorer','/evidence/sources'],
 [Dna,'Genome Explorer','/genome-explorer'],[Fingerprint,'Identity Investigation','/identity-investigation'],
 [FileText,'Research Cases','/research-cases'],[BrainCircuit,'AI Research Lab','/ai-lab'],
 [ChartColumn,'Research Analytics','/research-analytics'],
] as const

export function CoreWorkspace({session}:{session:CoreSession}){
 const {pathname: path,search}=useLocation()
 const navigate=useNavigate()
 const [menu,setMenu]=useState(false)
 const [mobile,setMobile]=useState(false)
 const [busy,setBusy]=useState(false)
 const [error,setError]=useState('')
 const group=path.split('/')[1]
 const title=titles[path]??'Research Workspace'
 const lab=group==='ai-lab'
 const heroTitle=lab?'AI Research Lab':title
 useEffect(()=>{document.title=title+' · ResistMap';window.scrollTo({top:0,behavior:'auto'})},[title,path])
 async function leave(){setBusy(true);setError('');try{await signOut(session);navigate('/login',{replace:true})}catch{setError('Sign out failed. Please try again.');setBusy(false)}}
 function content(){
  if(path==='/dashboard')return <CoreDashboard/>
  if(path==='/account-profile')return <Profile user={session.user} demo={false}/>
  if(lab)return <AILabWorkspace session={session} path={path}/>
  if(group==='research-cases')return <CoreCases session={session} path={path}/>
  if(group==='audit-events')return session.user.role==='admin'?<AuditLog offset={Number(new URLSearchParams(search).get('offset'))||0} selected={new URLSearchParams(search).get('id')??''}/>:<section className="sheet"><h2>Account activity</h2><p>Platform audit events require an administrator account.</p></section>
  return <CoreData session={session} path={path}/>
 }
 return <div className="rw core-workspace">
  <header className="sheet mast"><button className="hamburger" aria-label="Toggle navigation" aria-expanded={mobile} onClick={()=>setMobile(!mobile)}>{mobile?<X/>:<Menu/>}</button><Link to="/dashboard"><BrandLogo/></Link><span>AMR Research Workspace</span><button className="user-chip" aria-label={session.user.username+' account menu'} aria-expanded={menu} onClick={()=>setMenu(!menu)}><UserRound/><span>{session.user.username}</span><ChevronDown/></button>{menu&&<nav className="sheet pop" onClick={()=>setMenu(false)}><Link to="/account-profile">Account profile</Link><Link to="/onboarding/1">Guided tour</Link><Link to="/account-help">Account help</Link><button onClick={()=>void leave()} disabled={busy}>Sign Out</button></nav>}</header>
  <aside onClick={()=>setMobile(false)} className={'sheet rail'+(mobile?' open':'')} aria-label="Workspace navigation">{navigation.map(([Icon,label,url])=><Link key={url} to={url} aria-current={group===url.split('/')[1]?'page':undefined}><Icon/>{label}</Link>)}<Link to="/audit-events" aria-current={group==='audit-events'?'page':undefined}><Activity/>{session.user.role==='admin'?'Audit Events':'Account activity'}</Link><button className="minor" onClick={()=>void leave()} disabled={busy}><LogOut/>Sign Out</button></aside>
  <main aria-label="Workspace content" tabIndex={0} key={path}>{error&&<p role="alert">{error}</p>}<div className={'hero-band '+(lab?'lab-hero':path==='/dashboard'?'overview':path==='/account-profile'?'person':'folder')}>{lab&&<img src={hero} alt=""/>}<div className="crumb"><Layers/>Research workspace / {title}</div><h1>{heroTitle.split(' ').slice(0,-1).join(' ')} <em>{heroTitle.split(' ').at(-1)}</em></h1><p>{lab?'Explore the trained model and review your analysis results.':'Explore your authorized evidence and organize your research.'}</p><span className="mode"><Info/>Research workspace</span></div>{content()}<footer className="sheet"><Info/>Research use only · Authorized resources · No clinical recommendations</footer></main>
 </div>
}
