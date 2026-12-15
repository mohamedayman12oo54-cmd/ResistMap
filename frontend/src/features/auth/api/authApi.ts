export type AuthErrorKind = 'invalid' | 'unavailable' | 'network' | 'rate-limited' | 'denied'

export class AuthError extends Error {
  kind: AuthErrorKind
  retryAfter?: number
  constructor(kind: AuthErrorKind, retryAfter?: number) { super(kind); this.kind = kind; this.retryAfter = retryAfter }
}

export const authMessages: Record<AuthErrorKind | 'expired', string> = {
  invalid: 'Unable to sign in. Please check your credentials and try again.',
  unavailable: 'Sign in is temporarily unavailable. Please try again later.',
  network: 'Unable to connect to ResistMap. Please check your connection and try again.',
  'rate-limited': 'Too many sign-in attempts. Please try again later.',
  denied: 'You do not have permission to access this resource.',
  expired: 'Your session has expired. Please sign in again.',
}

export const coreMode=import.meta.env.MODE==='core'
const base = (import.meta.env.VITE_API_BASE_URL ?? '').trim().replace(/\/+$/, '')
const isJson = (r: Response) => (r.headers.get('content-type') ?? '').includes('application/json')

async function request(path: string, init: RequestInit): Promise<Response> {
  try { return await fetch(`${base}${path}`, { credentials: 'include', cache:'no-store', ...init, signal:AbortSignal.any([AbortSignal.timeout(path==='/api/v1/capabilities'?75000:10000),...(init.signal?[init.signal]:[])]) }) }
  catch { throw new AuthError('network') }
}

export type CoreSession={user:{id:string;username:string;role:'admin'|'researcher'};csrf_token:string}
export interface Session {
  user: { id: string; username: string; role: 'admin' | 'researcher';status:'approved'|'pending'|'rejected';profile:Record<string,string>;email:string|null;created:string;comment:string }
  csrf_token: string
}

export async function readSession(signal?:AbortSignal): Promise<Session | CoreSession | null> {
  const r = await request('/api/v1/auth/me', { signal,headers: { Accept: 'application/json' } })
  if (r.status === 401) return null
  if (!r.ok || !isJson(r)) throw new AuthError('unavailable')
  return parseSession(r)
}

async function parseSession(r: Response): Promise<Session|CoreSession> {
  const data = await r.json().catch(() => null)
  const user = data?.user
  if (typeof user?.id !== 'string' || !user.id || typeof user.username !== 'string' ||
      !user.username || !['admin', 'researcher'].includes(user.role) ||
      typeof data.csrf_token !== 'string' || !data.csrf_token) throw new AuthError('unavailable')
  if(coreMode){
    if(Object.keys(user).some(k=>!['id','username','role'].includes(k))||!(/^[a-f0-9]{8}-(?:[a-f0-9]{4}-){3}[a-f0-9]{12}$/i).test(user.id))throw new AuthError('unavailable')
  }else if(!['approved','pending','rejected'].includes(user.status)||!user.profile||typeof user.profile!=='object')throw new AuthError('unavailable')
  return data
}
export function isLocal(s:CoreSession|Session):s is Session{return !coreMode&&'status' in s.user}


export function getSession() {
  return readSession().catch(() => null)
}

export async function signOut(session: CoreSession) {
  const r = await request('/api/v1/auth/logout', {
    method: 'POST', headers: { 'X-CSRF-Token': session.csrf_token },
  })
  if (r.status !== 204 && r.status !== 401) throw new AuthError('unavailable')
}

export async function signIn(username: string, password: string): Promise<CoreSession|Session> {
  const r = await request('/api/v1/auth/login', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
    body: JSON.stringify({ username, password }),
  })
  if (r.status === 401) throw new AuthError('invalid')
  if (r.status === 403) throw new AuthError('denied')
  if (r.status === 429) throw new AuthError('rate-limited', Number(r.headers.get('retry-after')) || undefined)
  if (!r.ok || !isJson(r)) throw new AuthError('unavailable')
  const login = await parseSession(r)
  const session = await readSession()
  if (!session || session.user.id !== login.user.id) throw new AuthError('unavailable')
  return session
}


export const landing=({user}:Session|CoreSession)=>!('status' in user)?'/dashboard':user.status!=='approved'?'/request-access/pending':user.role==='admin'?'/admin/requests':'/dashboard'
export async function api<T>(path:string,s?:CoreSession,body?:unknown,signal?:AbortSignal):Promise<T>{
 const r=await request('/api/v1'+path,{signal,...(body===undefined?{}:{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':s?.csrf_token??''},body:JSON.stringify(body)})})
 if(r.status===401){
   if(!signal?.aborted&&typeof window!=='undefined')window.dispatchEvent(new Event('rm-expired'))
   throw Error(authMessages.expired)
 }
 if(r.status===204)return undefined as T
 if(!isJson(r))throw Error('Service unavailable')
 const data=await r.json()
 if(!r.ok){
   if(r.status===403)throw Error(authMessages.denied)
   if(r.status===429)throw Error(authMessages['rate-limited'])
   if(r.status>=500)throw Error('Service unavailable. Try again later.')
   throw Error(data?.error?.message||data?.message||'Request failed.')
 }
 return data
}
