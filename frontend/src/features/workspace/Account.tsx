import { useEffect, useState } from 'react'
import { Activity, BadgeCheck, Cpu, Database, Dna, IdCard, Info, Layers, Settings, ShieldCheck, UserRound, UsersRound } from 'lucide-react'
import { Link } from 'react-router-dom'
import {api,type CoreSession} from '../auth/api/authApi'
import { capabilityLabels, type Caps, type AuditPage } from './model'

function useRead<T>(path:string,example:T|null) {
  const [data,setData]=useState<T|null>(example)
  const [error,setError]=useState('')
  const [attempt,setAttempt]=useState(0)
  useEffect(()=>{
    if(example) return
    const controller=new AbortController()
    const timeout=setTimeout(()=>controller.abort(),path==='capabilities'?75000:12000)
    let live=true
    api<T>('/'+path,undefined,undefined,controller.signal)
      .then(value=>{
        if(!value || (path==='capabilities'?Object.keys(capabilityLabels).some(k=>typeof (value as Record<string,unknown>)[k]!=='string'):!Array.isArray((value as Record<string,unknown>).items)))throw Error('Unexpected response.')
        if(live)setData(value)
      })
      .catch(e=>{if(live)setError(e.message || 'Connection failed.')})
      .finally(()=>clearTimeout(timeout))
    return ()=>{live=false;clearTimeout(timeout);controller.abort()}
  },[path,attempt,example])
  const message=error?<p role="alert">{error} <button className="minor" onClick={()=>{setError('');setAttempt(attempt+1)}}>Retry</button></p>:!data?<p role="status">Loading…</p>:null
  return {data,message}
}
const sample:Caps={data_mode:'sample_only', genomic:'unavailable',surveillance:'out_of_scope',ml:'disabled',external_disclosure:'disabled',contract_version:'Local demo'}
const icons=[Database,Dna,Activity,Cpu,ShieldCheck,Layers]
export function Profile({user,demo}:{user:CoreSession['user'];demo:boolean}){
  const {data,message}=useRead<Caps>('capabilities',demo?sample:null)
  return <>
    <div className="profile-grid">
      <section className="sheet identity"><h2><UsersRound/>Account Information</h2>
        <dl>
          <div><dt><IdCard/>User ID</dt><dd>{user.id}</dd></div>
          <div><dt><UserRound/>Username</dt><dd>{user.username}</dd></div>
          <div><dt><BadgeCheck/>Role</dt><dd>{user.role}</dd></div>
        </dl>
      </section>
      <section className="sheet"><h2><Settings/>Platform Capabilities</h2>{message}
        <dl>{Object.entries(capabilityLabels).map(([key,label],i)=>{
          const Icon=icons[i]
          return <div key={key}><dt><Icon/>{label}</dt><dd>{data?.[key as keyof Caps]?.replaceAll('_',' ') ?? 'Not loaded'}</dd></div>
        })}</dl>
      </section>
    </div>
    <section className="sheet callout"><Info/><ul><li>Account role does not automatically grant source-data access.</li><li>{demo?'This example is separate from your signed-in account.':'Capabilities reflect the current system configuration.'}</li></ul></section>
  </>
}
export function AuditLog({offset,selected}:{offset:number;selected:string}){
  const {data,message}=useRead<AuditPage>('audit-events?limit=10&offset='+offset,null)
  const url='/audit-events?offset='+offset
  const item=data?.items.find(event=>event.id===selected)
  return <section className="sheet"><h2>Administrator audit log</h2>{message}
    {data && (selected?<>{item?<dl>{Object.entries(item).map(([k,v])=><div key={k}><dt>{k.replaceAll('_',' ')}</dt><dd>{v??'—'}</dd></div>)}</dl>:<p>Event not on this page.</p>}<Link to={url}>Back to events</Link></>:<>
    <div className="scroll-table"><table><thead><tr><th>Action</th><th>Time</th><th>Outcome</th></tr></thead>
    <tbody>{data.items.map(event=><tr key={event.id}><td><Link to={'/audit-events/detail?offset='+offset+'&id='+encodeURIComponent(event.id)}>{event.action}</Link></td><td>{new Date(event.created_at).toLocaleString()}</td><td>{event.outcome}</td></tr>)}</tbody></table></div>
    {!data.items.length && <p>No events.</p>}
    <div className="actions">{offset>0 && <Link to={'/audit-events?offset='+(offset-10)}>Previous</Link>}{data.has_more && <Link to={'/audit-events?offset='+(offset+10)}>Next</Link>}</div></>)}
  </section>
}

