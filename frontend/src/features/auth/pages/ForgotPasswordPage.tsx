import BrandLogo from '../../public-site/components/BrandLogo'
import art from '../../../assets/auth/forgot-icon.png'
import {at,Fit,useFit} from '../fit'
import '../../onboarding/set-password.css'
import { useEffect, useRef, useState } from 'react'
import { Link } from 'react-router-dom'
import { ArrowLeft, ArrowRight, Copy, Download, Mail, Info } from 'lucide-react'
import './account-help.css'
import {coreMode} from '../api/authApi'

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
  const page=useRef<HTMLElement>(null)
  useFit(page)
  return <main ref={page} className="sp">
   <div className="sp-stage">
    <Link className="sp-brand p" style={at(66,24,296,66)} to="/"><BrandLogo/></Link>
    <i className="sp-accent p" style={at(66,101,89,4)}/>
    <p className="sp-desc p" style={at(66,119)}><Fit w={421}>Antimicrobial Resistance Research Platform</Fit></p>
    <p className="sp-head p" style={at(66,165)}>Return to your <br/><span className="accent">research.</span></p>
    <p className="sp-text p" style={at(65,345)}>Recover access to your <br/>research workspace.</p>
    <section className="sp-card">
     <div className="sp-surface p" style={at(725,21,920,891)}/>
     <img alt="" src={art} className="sp-art p" style={at(935,48,486,236)} />
     <h1 className="p" style={at(828,283)}><Fit w={720}>Forgot your password?</Fit></h1>
     <p className="sp-sub p" style={at(854,370)}><Fit w={658}>Enter the email address associated with your account.</Fit></p>
      <form onSubmit={e=>{
        e.preventDefault()
        const email=new FormData(e.currentTarget).get('email')
        setDraft('Subject: ResistMap account recovery\n\nPlease help me recover access to my ResistMap account. My work email is '+email+'. Please let me know how to verify my identity.')
      }}>
        <label className="sp-label p" style={at(812,440)} htmlFor="recovery-email">Email Address</label>
        <div className="sp-box p" style={at(812,480,754,70)}><Mail aria-hidden/><input id="recovery-email" name="email" type="email" autoComplete="email" required maxLength={254} placeholder="Enter your email address"/></div>
        <p className="sp-note p" style={at(812,580,754,80)}><Info/><span className="sp-note-text">Prepare a message for your administrator. <br/>No email is sent automatically.</span></p>
        <button className="sp-submit p" style={at(794,697,790,70)}>Prepare Recovery Request <ArrowRight/></button>
      </form>
      <i className="sp-rule p" style={at(790,806,794,2)}/>
      <Link className="sp-home p" style={at(790,834,300,40)} to="/login"><ArrowLeft/>Back to Sign In</Link>
    </section></div>
    {draft && <RequestDraft text={draft} close={()=>setDraft('')}/>}
  </main>
}

export function AccountHelpPage(){
  const [draft,setDraft]=useState('')
  useEffect(()=>{document.title='Account help | ResistMap'},[])
  return <main className="rm-help"><section>
    <Link to="/"><ArrowLeft size={16}/>ResistMap home</Link>
    <h1>Account help</h1>
    <h2>Need an account?</h2>
    {coreMode?<><p>Prepare a request for your administrator. Accounts in this workspace are provisioned by an administrator.</p>
    <form onSubmit={e=>{e.preventDefault();const fields=new FormData(e.currentTarget);setDraft('ResistMap research access request\n\nName: '+fields.get('name')+'\nEmail: '+fields.get('email')+'\nResearch purpose: '+fields.get('purpose'))}}>
      <label>Your name<input name="name" autoComplete="name" required maxLength={200}/></label>
      <label>Professional email<input name="email" autoComplete="email" type="email" required maxLength={254}/></label>
      <label>Research purpose<textarea name="purpose" required maxLength={4000}/></label>
      <button type="submit">Prepare Access Request</button>
    </form></>:<><p>Submit your request and sign in to track its status.</p><Link to="/request-access">Submit an access request →</Link></>}
    <h2>Forgot your password?</h2><Link to="/forgot-password">Get recovery help →</Link>
    <h2>Can’t connect?</h2><p>Check the server first. If it responds but you still cannot sign in, contact your administrator.</p>
    <a href="/status.html">Check server status →</a>
    <hr/><Link to="/login">Return to sign in</Link>
  </section>{draft&&<RequestDraft text={draft} close={()=>setDraft('')}/>}</main>
}
