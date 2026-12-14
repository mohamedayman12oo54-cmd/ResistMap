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

const base = (import.meta.env.VITE_API_BASE_URL ?? '').trim().replace(/\/+$/, '')
const isJson = (r: Response) => (r.headers.get('content-type') ?? '').includes('application/json')

async function request(path: string, init: RequestInit): Promise<Response> {
  try { return await fetch(`${base}${path}`, { credentials: 'include', signal: AbortSignal.timeout(10000), cache: 'no-store', ...init }) }
  catch { throw new AuthError('network') }
}

export interface Session {
  user: { id: string; username: string; role: 'admin' | 'researcher' }
  csrf_token: string
}

export async function readSession(): Promise<Session | null> {
  const r = await request('/api/v1/auth/me', { headers: { Accept: 'application/json' } })
  if (r.status === 401) return null
  if (!r.ok || !isJson(r)) throw new AuthError('unavailable')
  return parseSession(r)
}

async function parseSession(r: Response): Promise<Session> {
  const data = await r.json().catch(() => null)
  const user = data?.user
  if (typeof user?.id !== 'string' || !user.id || typeof user.username !== 'string' ||
      !user.username || !['admin', 'researcher'].includes(user.role) ||
      typeof data.csrf_token !== 'string' || !data.csrf_token) throw new AuthError('unavailable')
  return data
}

export function getSession() {
  return readSession().catch(() => null)
}

export async function signOut(session: Session) {
  const r = await request('/api/v1/auth/logout', {
    method: 'POST', headers: { 'X-CSRF-Token': session.csrf_token },
  })
  if (r.status !== 204 && r.status !== 401) throw new AuthError('unavailable')
}

export async function signIn(username: string, password: string): Promise<Session> {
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

