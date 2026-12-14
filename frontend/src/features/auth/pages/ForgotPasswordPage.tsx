import { useEffect, useRef, useState } from 'react'
import { Link } from 'react-router-dom'
import { ArrowLeft, Check, Copy, Download, KeyRound } from 'lucide-react'
import './account-help.css'

export function RequestDraft({ text, close }: {text:string; close:()=>void}) {
  const modal = useRef<HTMLDialogElement>(null)
  const [message, setMessage] = useState('')
  useEffect(() => {
    const el = modal.current!
    el.showModal()
    return () => el.close()
  }, [])
  async function copy() {
    try {
      await navigator.clipboard.writeText(text)
      setMessage('Copied to clipboard.')
    } catch {
      modal.current?.querySelector('textarea')?.select()
      setMessage('Select the message and copy it manually.')
    }
  }
  return <dialog ref={modal} className="rm-draft" aria-labelledby="draft-title" onCancel={close}>
    <h2 id="draft-title">Review your request</h2>
    <p>Nothing has been sent. Share this draft directly with your organization’s ResistMap administrator. Never include your password.</p>
    <textarea aria-label="Request draft" readOnly value={text} />
    <div>
      <button type="button" onClick={copy}><Copy size={17}/>Copy</button>
      <a download="ResistMap-request.txt" href={'data:text/plain;charset=utf-8,'+encodeURIComponent(text)}><Download size={17}/>Download</a>
      <button type="button" onClick={close}>Close</button>
    </div>
    <p role="status">{message}</p>
  </dialog>
}

export function ForgotPasswordPage() {
  const [draft,setDraft]=useState('')
  useEffect(()=>{ document.title='Account recovery | ResistMap' },[])
  return <main className="rm-help">
    <section>
      <Link to="/login"><ArrowLeft size={16}/>Back to sign in</Link>
      <KeyRound className="rm-key" size={32}/>
      <h1>Recover your account</h1>
      <p>ResistMap uses administrator-assisted recovery. Prepare a message for the person who manages access at your organization.</p>
      <form onSubmit={e=>{
        e.preventDefault()
        const email=new FormData(e.currentTarget).get('email')
        setDraft('Subject: ResistMap account recovery\n\nPlease help me recover access to my ResistMap account. My work email is '+email+'. Please let me know how to verify my identity.')
      }}>
        <label htmlFor="recovery-email">Work email</label>
        <input id="recovery-email" name="email" type="email" autoComplete="email" required maxLength={254} placeholder="name@institution.org"/>
        <button><Check size={18}/>Prepare recovery request</button>
      </form>
      <p>This page does not send email or change your password.</p>
      <Link to="/account-help">More sign-in help</Link>
    </section>
    {draft && <RequestDraft text={draft} close={()=>setDraft('')}/>}
  </main>
}

export function AccountHelpPage(){
  useEffect(()=>{document.title='Account help | ResistMap'},[])
  return <main className="rm-help"><section>
    <Link to="/"><ArrowLeft size={16}/>ResistMap home</Link>
    <h1>Account help</h1>
    <h2>Need an account?</h2><p>Prepare a request and share it with your administrator. Only your administrator can confirm approval.</p>
    <Link to="/request-access">Prepare an access request →</Link>
    <h2>Forgot your password?</h2><Link to="/forgot-password">Get recovery help →</Link>
    <h2>Can’t connect?</h2><p>Check the server first. If it responds but you still cannot sign in, contact your administrator.</p>
    <a href="/status.html">Check server status →</a>
    <hr/><Link to="/login">Return to sign in</Link>
  </section></main>
}
