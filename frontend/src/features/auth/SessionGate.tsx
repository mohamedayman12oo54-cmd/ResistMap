import { useEffect, useState } from 'react'
import { Navigate, Outlet, useLocation } from 'react-router-dom'
import { readSession, type Session } from './api/authApi'

export function SessionGate() {
  const { key } = useLocation()
  return <Check key={key} />
}

function Check() {
  const [session, setSession] = useState<Session | null | 'loading' | 'error'>('loading')
  useEffect(() => {
    let active = true
    readSession().then(value => { if (active) setSession(value) })
      .catch(() => { if (active) setSession('error') })
    return () => { active = false }
  }, [])
  if (session === 'loading') return <p role="status">Checking session…</p>
  if (session === 'error') return <main style={{padding:32}}>
    <p role="alert">Could not verify your session.</p>
    <button onClick={() => location.reload()}>Retry</button> · <a href="/status.html">Server status</a>
  </main>
  return session ? <Outlet context={session} /> : <Navigate to="/login?reason=expired" replace />
}
