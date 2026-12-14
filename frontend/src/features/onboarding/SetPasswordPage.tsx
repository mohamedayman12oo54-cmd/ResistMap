import { useEffect, useId, useRef, useState, type FormEvent } from 'react'
import { ArrowLeft, ArrowRight, CircleAlert, Eye, EyeOff, Info, Lock } from 'lucide-react'
import { Link, useLocation } from 'react-router'
import BrandLogo from '../public-site/components/BrandLogo'
import lockArt from '../../assets/auth/password-lock.webp'
import { at, Fit, useFit } from '../auth/fit'
import './set-password.css'

type Name = 'newPassword' | 'confirmPassword'

export default function SetPasswordPage() {
  // The form is shown only when the approval step reported it (router state),
  // Opening the URL directly must not claim an approval exists.
  const state = useLocation().state as { approved?: boolean } | null
  const confirmed = state?.approved === true
  const id = useId()
  const [values, setValues] = useState<Record<Name, string>>({ newPassword: '', confirmPassword: '' })
  const [show, setShow] = useState<Record<Name, boolean>>({ newPassword: false, confirmPassword: false })
  const [errors, setErrors] = useState<Partial<Record<Name, string>>>({})
  const [notice, setNotice] = useState('')
  const refs = { newPassword: useRef<HTMLInputElement>(null), confirmPassword: useRef<HTMLInputElement>(null) }
  const page = useRef<HTMLElement>(null)
  useFit(page)
  useEffect(() => { document.title = `${confirmed ? 'Set Password' : 'Request Status'} | ResistMap` }, [confirmed])

  const set = (name: Name, value: string) => {
    setValues((p) => ({ ...p, [name]: value }))
    setErrors((p) => ({ ...p, [name]: undefined }))
    setNotice('')
  }

  function onSubmit(e: FormEvent) {
    e.preventDefault()
    const next: Partial<Record<Name, string>> = {}
    if (!values.newPassword) next.newPassword = 'Please enter a new password.'
    if (!values.confirmPassword) next.confirmPassword = 'Please confirm your new password.'
    else if (values.newPassword && values.newPassword !== values.confirmPassword) next.confirmPassword = 'The passwords do not match.'
    setErrors(next)
    const first = (['newPassword', 'confirmPassword'] as Name[]).find((n) => next[n])
    if (first) { setNotice('Please review the highlighted fields and try again.'); refs[first].current?.focus(); return }
    // No password-setup endpoint exists yet: never simulate success, never keep or log the password.
    setNotice('Password setup is temporarily unavailable. Please try again later.')
  }

  const field = (name: Name, label: string, w: number, lx: number, ly: number, box: [number, number, number, number], placeholder: string) => (
    <div className="sp-field">
      <label className="sp-label p" htmlFor={`${id}-${name}`} style={at(lx, ly)}><Fit w={w}>{label}</Fit></label>
      <div className="sp-box p" data-invalid={!!errors[name]} style={at(...box)}>
        <Lock aria-hidden strokeWidth={1.6} />
        <input ref={refs[name]} id={`${id}-${name}`} name={name} type={show[name] ? 'text' : 'password'} autoComplete="new-password"
          autoCapitalize="none" spellCheck={false} placeholder={placeholder} value={values[name]} onChange={(e) => set(name, e.target.value)}
          aria-invalid={!!errors[name]} aria-describedby={errors[name] ? `${id}-${name}-err` : undefined} />
        <button type="button" className="sp-eye" onClick={() => setShow((p) => ({ ...p, [name]: !p[name] }))}
          aria-label={`${show[name] ? 'Hide' : 'Show'} ${label.toLowerCase()}`} aria-pressed={show[name]}>
          {show[name] ? <EyeOff aria-hidden strokeWidth={1.6} /> : <Eye aria-hidden strokeWidth={1.6} />}
        </button>
      </div>
      {errors[name] && <p className="sp-err p" id={`${id}-${name}-err`} style={at(box[0] + 28, box[1] + box[3] + 3)} role="alert">{errors[name]}</p>}
    </div>
  )

  return (
    <main className="sp" ref={page}>
      <div className="sp-stage">
        <Link className="sp-brand p" style={at(66, 24, 296, 66)} to="/" aria-label="ResistMap home"><BrandLogo /></Link>
        <i className="sp-accent p" style={at(66, 101, 89, 4)} aria-hidden />
        <p className="sp-desc p" style={at(66, 119)}><Fit w={419}>Antimicrobial Resistance Research Platform</Fit></p>
        {confirmed ? <>
          <p className="sp-head p" style={at(66, 170)}>
            <Fit w={595}>Complete your setup.</Fit>{' '}<br /><span className="accent"><Fit w={597}>Begin your research.</Fit></span>
          </p>
          <p className="sp-text p" style={at(65, 345)}>
            <Fit w={365}>Create your password to activate</Fit>{' '}<br />
            <Fit w={261}>your approved account.</Fit>
          </p>
        </> : <>
          <p className="sp-head p" style={at(66, 170)}>
            <Fit w={418}>Your research</Fit>{' '}<br /><span className="accent"><Fit w={590}>journey starts here.</Fit></span>
          </p>
          <p className="sp-text p" style={at(65, 345)}>
            <Fit w={429}>Request access to a research-focused</Fit>{' '}<br />
            <Fit w={407}>environment for AMR evidence work.</Fit>
          </p>
        </>}

        <section className="sp-card" aria-labelledby="sp-title">
          <div className="sp-surface p" style={at(725, 21, 920, 891)} aria-hidden />

          {confirmed ? <>
            <img className="sp-art p" style={at(975, 28, 420, 234)} src={lockArt} alt="" width={420} height={234} />
            <h1 className="p" style={at(922, 256)} id="sp-title"><Fit w={531}>Set your password</Fit></h1>
            <p className="sp-sub p" style={at(869, 334.5)}><Fit w={636}>Create a password to complete your account setup.</Fit></p>

            <form onSubmit={onSubmit} noValidate>
              {field('newPassword', 'New Password', 143, 817, 389, [812, 421, 756, 58], 'Enter your new password')}
              {field('confirmPassword', 'Confirm Password', 185, 816, 496, [812, 528, 756, 58], 'Confirm your new password')}
              <p className="sp-hint p" style={at(817, 605, 420, 32)}><Info aria-hidden strokeWidth={1.8} /><span className="sp-hint-text"><Fit w={276}>Use a strong, unique password.</Fit></span></p>
              <p className={`sp-note p${notice ? ' is-alert' : ''}`} style={at(784, 655, 808, 55)} role="status">
                {notice ? <CircleAlert aria-hidden strokeWidth={1.8} /> : <Info aria-hidden strokeWidth={1.8} />}
                <span className="sp-note-text">{notice || <Fit w={591}>Research access remains subject to your assigned permissions.</Fit>}</span>
              </p>
              <button className="sp-submit p" style={at(778, 735, 820, 64)} type="submit"><Fit w={173}>Set Password</Fit><ArrowRight aria-hidden strokeWidth={1.6} /></button>
            </form>
          </> : <>
            <h1 className="p" style={at(928, 221.5)} id="sp-title"><Fit w={510}>No request to show</Fit></h1>
            <p className="sp-sub p" style={at(885, 316, 596)}>
              We couldn’t confirm an approved account in this session. Start from Request Access.
            </p>
            <Link className="sp-restart p" style={at(1010, 420, 346)} to="/request-access">Go to Request Access</Link>
          </>}

          <i className="sp-rule p" style={at(780, 827, 817, 2)} aria-hidden />
          <Link className="sp-home p" style={at(782, 848, 260, 32)} to="/"><ArrowLeft aria-hidden strokeWidth={2.2} /><Fit w={142}>Back to Home</Fit></Link>
        </section>
      </div>
    </main>
  )
}
