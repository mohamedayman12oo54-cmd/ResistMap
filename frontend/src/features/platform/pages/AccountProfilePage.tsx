import { useState } from 'react'
import { Link, useNavigate, useOutletContext } from 'react-router-dom'
import { signOut, type Session } from '../../auth/api/authApi'

export function AccountProfilePage() {
  const session = useOutletContext<Session>()
  const navigate = useNavigate()
  const [state, setState] = useState('idle')
  async function logout() {
    setState('pending')
    try {
      await signOut(session)
      navigate('/login', { replace: true })
    } catch { setState('error') }
  }
  return <main style={{ minHeight:'100vh', padding:'8vh 5vw', background:'#eff6f6', color:'#15374a' }}>
    <section style={{ maxWidth:540, margin:'auto', background:'white', padding:'clamp(20px,5vw,48px)', borderRadius:20 }}>
      <Link to="/dashboard" style={{color:'#00685e'}}>← ResistMap dashboard</Link>
      <h1 style={{fontSize:28,fontWeight:700,marginBlock:24}}>Account profile</h1>
      <dl style={{display:'grid',gridTemplateColumns:'auto 1fr',gap:18,marginBottom:32}}>
        <dt>Username</dt><dd style={{overflowWrap:'anywhere'}}>{session.user.username}</dd>
        <dt>Role</dt><dd>{session.user.role}</dd>
      </dl>
      {state === 'error' && <p role="alert">Could not confirm sign out. Please retry.</p>}
      <button style={{background:'#00685e',color:'white',padding:'12px 24px',borderRadius:10,cursor:'pointer'}}
        disabled={state === 'pending'} onClick={logout}>{state === 'pending' ? 'Signing out…' : 'Sign out'}</button>
    </section>
  </main>
}
