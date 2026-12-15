import {useEffect,useState} from 'react'
import {Navigate,Outlet,useLocation,useNavigate} from 'react-router-dom'
import {api,isLocal,readSession,type CoreSession,type Session} from './api/authApi'
import {CoreWorkspace} from '../workspace/CoreWorkspace'
import type {Store} from '../workspace/model'

type Result={session:Session;version:number;store:Store}|{core:CoreSession}|string
export function SessionGate(){
 const route=useLocation()
 const navigate=useNavigate()
 const [result,set]=useState<{route:typeof route;state:Result}>()
 useEffect(()=>{
 const controller=new AbortController()
 const signal=controller.signal
 const expire=()=>navigate('/login?reason=expired',{replace:true})
 async function load():Promise<Result>{
 const session=await readSession(signal)
 if(!session)return '/login?reason=expired'
 if(!isLocal(session))return {core:session}
 if(session.user.status!=='approved')return '/request-access/pending'
 const data=await api<{owner:string;version:number;store:Store}>('/workspace',session,undefined,signal)
 if(data.owner!==session.user.id||!Number.isSafeInteger(data.version)||!Array.isArray(data.store?.folders)||!Array.isArray(data.store?.log))throw Error('Invalid workspace')
 return {session,version:data.version,store:data.store}
 }
 const finish=(state:Result)=>{if(!signal.aborted)set({route,state})}
 window.addEventListener('rm-expired',expire)
 load().then(finish).catch(()=>finish('error'))
 return ()=>{controller.abort();window.removeEventListener('rm-expired',expire)}
 },[route,navigate])
 if(!result||result.route!==route)return <p role="status">Loading workspace…</p>
 const state=result.state
 if(typeof state!=='string')return 'core' in state?<CoreWorkspace session={state.core}/>:<Outlet context={state}/>
 if(state==='error')return <button onClick={()=>location.reload()}>Unable to load account. Retry</button>
 return <Navigate to={state} replace/>
}
