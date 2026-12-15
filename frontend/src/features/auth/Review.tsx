import RequestSubmittedPage from '../onboarding/RequestSubmittedPage'
import AccessApprovedPage from '../onboarding/AccessApprovedPage'
import {useLocation} from 'react-router-dom'
import PendingApprovalPage from '../onboarding/PendingApprovalPage'
import {useState,useEffect,type FormEvent} from 'react'
import {Link,useNavigate} from 'react-router-dom'
import {api,isLocal,landing,readSession,signOut,type Session} from './api/authApi'
import './pages/account-help.css'
import './review.css'
type User=Session['user']
function PasswordForm({session}:{session:Session}){
 const go=useNavigate()
 const [error,set]=useState('')
 const [busy,wait]=useState(false)
 async function submit(e:FormEvent<HTMLFormElement>){
 e.preventDefault()
 const data=new FormData(e.currentTarget)
 const password=data.get('password')
 if(password!==data.get('confirm'))return set('Passwords do not match.')
 wait(true)
 try{
 await api('/auth/password',session,{current:data.get('current'),next:password})
 go('/login',{replace:true})
 }catch(err){set(String(err));wait(false)}
 }
 return <form className="rm-review" onSubmit={submit}>
 <h2>Change password</h2>
 <p>Use at least 15 characters. You will need to sign in again.</p>
 {session&&<label>Current password<input required name="current" autoComplete="current-password" type="password"/></label>}
 {['password','confirm'].map((name,i)=><label key={name}>{i?'Confirm password':'New password'}<input required type="password" autoComplete="new-password" minLength={15} maxLength={256} name={name}/></label>)}
 {error&&<p role="alert">{error}</p>}
 <div><button disabled={busy}>Save password</button></div>
 </form>
}
export function PasswordChange({session}:{session:Session}){
 const u=session.user
 return <section className="sheet rm-review"><h2>{u.profile.firstName} {u.profile.lastName}</h2><p>{[u.email,u.profile.institution,u.profile.country,u.profile.background].filter(Boolean).join(' · ')}</p><PasswordForm session={session}/></section>
}
function usePoll<T>(load:()=>Promise<T>){
 const [value,set]=useState<T>()
 const [error,report]=useState('')
 const [key,refresh]=useState(0)
 useEffect(()=>{
 let live=true,timer:number
 async function tick(){
 try{const v=await load();if(live){set(v);report('')}}
 catch(e){if(live)report(String(e))}
 if(live)timer=window.setTimeout(tick,5000)
 }
 void tick()
 return ()=>{live=false;clearTimeout(timer)}
 },[load,key])
 return {value,error,report,reload:()=>refresh(n=>n+1)}
}
export function StatusPage(){
 const {value:current,error,report,reload}=usePoll(readSession)
 const s=current&&isLocal(current)?current:null
 const u=s?.user
 const {pathname}=useLocation()
 const [checked,mark]=useState<Session>()
 if(u?.status==='approved'&&u.email)return <AccessApprovedPage confirmed comment={u.comment}/>
 if(u?.status==='pending'&&pathname==='/request-access/submitted')return <RequestSubmittedPage confirmed/>
 if(s&&u?.status==='pending')return <PendingApprovalPage
   notice={error?'Could not check your request. Please retry.':checked&&checked!==s?'Status checked · Still awaiting review':''}
   refresh={()=>{mark(s);reload()}}
   leave={()=>signOut(s).then(()=>location.hash='/login').catch(e=>report(String(e)))}
 />
 return <main className="rm-help"><section className="rm-review">
 {s&&u?<><h1>{u.status==='approved'?'Access approved':'Request declined'}</h1>
 <p>{u.username} · {new Date(u.created).toLocaleString('en-GB',{dateStyle:'medium',timeStyle:'short'})}</p>
 {u.comment&&<p>Administrator message — {u.comment}</p>}
 {u.status==='approved'&&<Link to={landing(s)}>Open workspace →</Link>}
 <div><button onClick={reload}>Refresh</button><button onClick={()=>signOut(s).then(()=>location.hash='/login').catch(e=>report(String(e)))}>Sign out</button></div></>:s===null?<Link to="/login">Sign in to view your request →</Link>:!error&&'Checking request…'}
 {error&&<p role="alert">{error}</p>}
 </section></main>
}
const requests=()=>api<User[]>('/admin/requests')
export function ReviewPanel({session}:{session:Session}){
 const {value:rows,error,report,reload}=usePoll(requests)
 const [filter,select]=useState('pending')
 const [busy,wait]=useState(false)
 const list=rows?.filter(r=>r.status===filter)
 async function decide(e:FormEvent<HTMLFormElement>,id:string){
 e.preventDefault()
 const status=(e.nativeEvent as SubmitEvent).submitter?.getAttribute('value')
 if(!status)return
 wait(true)
 try{await api('/admin/requests',session,{id,status,comment:new FormData(e.currentTarget).get('comment')});reload()}
 catch(err){report(String(err))}
 finally{wait(false)}
 }
 return <section className="sheet rm-review"><h2>Review applications</h2>
 <div>{['pending','approved','rejected'].map(k=><button key={k} aria-pressed={k===filter} onClick={()=>select(k)}>{k} ({rows?.filter(r=>r.status===k).length??'…'})</button>)}</div>
 {error&&<p role="alert">{error}</p>}
 {list?.length===0&&<p>No {filter} applications.</p>}
 {list?.map(({profile:p,...r})=><article key={r.id}>
 <h3>{p.firstName} {p.lastName} · {r.username}</h3><p>{r.email} · {new Date(r.created).toLocaleString()}</p>
 <p>{[p.institution,p.country,p.background].filter(Boolean).join(' · ')}</p><p>{p.purpose}</p>
 {filter==='pending'?<form onSubmit={e=>decide(e,r.id)}><label>Message to applicant (optional)<textarea name="comment" maxLength={500}/></label>
 <div><button disabled={busy} value="approved">Approve</button><button disabled={busy} value="rejected">Reject</button></div></form>:<p>{r.comment}</p>}
 </article>)}</section>
}