import { useEffect, useId, useRef, useState, type FormEvent } from 'react'
import { ArrowLeft, ArrowRight, CircleAlert, Dna, Eye, EyeOff, FlaskConical, Info, Layers, LoaderCircle, Lock, User, UserPlus } from 'lucide-react'
import { Link, useNavigate, useSearchParams } from 'react-router'
import BrandLogo from '../../public-site/components/BrandLogo'
import sceneMobile from '../../../assets/auth/auth-scene-mobile.webp'
import { AuthError, authMessages, getSession, signIn } from '../api/authApi'
import { at, Fit, useFit } from '../fit'
import '../sign-in.css'

/** Where a verified session goes next: the research workspace dashboard. */
const WORKSPACE_PATH = '/dashboard'

export default function SignInPage() {
  const navigate = useNavigate()
  const [params] = useSearchParams()
  const [username, setUsername] = useState('')
  const [password, setPassword] = useState('')
  const [show, setShow] = useState(false)
  const [busy, setBusy] = useState(false)
  const [errors, setErrors] = useState<{ username?: string; password?: string }>({})
  const [notice, setNotice] = useState<string | null>(params.get('reason') === 'expired' ? authMessages.expired : null)
  const userRef = useRef<HTMLInputElement>(null)
  const passRef = useRef<HTMLInputElement>(null)
  const id = useId()
  const page = useRef<HTMLDivElement>(null)
  useFit(page)

  useEffect(() => {
    document.title = 'Sign In | ResistMap'
    let live = true
    getSession().then((s) => { if (live && s) navigate(WORKSPACE_PATH, { replace: true }) })
    return () => { live = false }
  }, [navigate])

  async function onSubmit(e: FormEvent) {
    e.preventDefault()
    if (busy) return
    const next: typeof errors = {}
    if (!username.trim()) next.username = 'Please enter your username.'
    if (!password) next.password = 'Please enter your password.'
    setErrors(next)
    if (next.username) { userRef.current?.focus(); return }
    if (next.password) { passRef.current?.focus(); return }
    setNotice(null)
    setBusy(true)
    try {
      await signIn(username.trim(), password)
      navigate(WORKSPACE_PATH, { replace: true })
    } catch (err) {
      setNotice(authMessages[err instanceof AuthError ? err.kind : 'unavailable'])
      setBusy(false)
    }
  }

  const userErr = `${id}-user-err`
  const passErr = `${id}-pass-err`
  return (
    <div className="si" ref={page}>
      <div className="si-stage">
        <Link className="si-brand p" style={at(68, 25, 304, 64)} to="/" aria-label="ResistMap home"><BrandLogo /></Link>
        <i className="si-accent p" style={at(70, 107, 89, 3)} aria-hidden />
        <p className="si-descriptor p" style={at(70, 127)}><Fit w={458}>Antimicrobial Resistance Research Platform</Fit></p>
        <picture className="si-art"><img src={sceneMobile} alt="" width={1100} height={544} decoding="async" /></picture>
        <p className="si-headline p" style={at(70, 185)}>
          <Fit w={508}>A research environment</Fit>{' '}<br />
          <Fit w={381}>for AMR evidence</Fit>{' '}<br />
          <Fit w={260}>exploration.</Fit>
        </p>

        <ul className="si-features" aria-label="Research focus">
          <li className="p" style={at(77, 776, 220)}><FlaskConical aria-hidden strokeWidth={1.5} /><Fit w={123}>Lab Evidence</Fit></li>
          <li className="p" style={at(329, 776, 220)}><Dna aria-hidden strokeWidth={1.5} /><Fit w={167}>Genomic Context</Fit></li>
          <li className="p" style={at(575, 776, 220)}><Layers aria-hidden strokeWidth={1.5} /><Fit w={151}>Research Cases</Fit></li>
        </ul>

        <Link className="si-back" to="/"><ArrowLeft aria-hidden />Back to Home</Link>

        <section className="si-card p" style={at(932, 40, 711, 862)} aria-labelledby={`${id}-h`}>
          <Link className="si-card-logo p" style={at(195, 41, 322, 66)} to="/" aria-label="ResistMap home"><BrandLogo /></Link>
          <h1 className="p" style={at(128, 141)} id={`${id}-h`}><Fit w={453}>Sign In to ResistMap</Fit></h1>
          <p className="si-sub p" style={at(75, 216)}><Fit w={560}>Access your research workspace and authorized data.</Fit></p>

          {notice && <div className="si-error p" style={at(48, 247, 614, 32)} role="alert"><CircleAlert aria-hidden /><span>{notice}</span></div>}

          <form onSubmit={onSubmit} noValidate>
            <label className="sr-only" htmlFor={`${id}-u`}>Username</label>
            <div className="si-input p" style={at(48, 282, 614, 66)} data-invalid={!!errors.username}>
              <User aria-hidden strokeWidth={1.6} />
              <input ref={userRef} id={`${id}-u`} type="text" name="username" autoComplete="username" autoCapitalize="none" spellCheck={false} placeholder="Username" required
                value={username} onChange={(e) => { setUsername(e.target.value); setErrors((p) => ({ ...p, username: undefined })) }}
                aria-invalid={!!errors.username} aria-describedby={errors.username ? userErr : undefined} disabled={busy} />
            </div>
            {errors.username && <p className="si-field-err p" style={at(72, 349)} id={userErr}>{errors.username}</p>}

            <label className="sr-only" htmlFor={`${id}-p`}>Password</label>
            <div className="si-input p" style={at(48, 369, 614, 66)} data-invalid={!!errors.password}>
              <Lock aria-hidden strokeWidth={1.6} />
              <input ref={passRef} id={`${id}-p`} type={show ? 'text' : 'password'} name="password" autoComplete="current-password" placeholder="Password" required
                value={password} onChange={(e) => { setPassword(e.target.value); setErrors((p) => ({ ...p, password: undefined })) }}
                aria-invalid={!!errors.password} aria-describedby={errors.password ? passErr : undefined} disabled={busy} />
              <button type="button" className="si-eye" onClick={() => setShow(!show)} aria-label={show ? 'Hide password' : 'Show password'} aria-pressed={show}>
                {show ? <Eye aria-hidden strokeWidth={1.6} /> : <EyeOff aria-hidden strokeWidth={1.6} />}
              </button>
            </div>
            {errors.password && <p className="si-field-err p" style={at(72, 437)} id={passErr}>{errors.password}</p>}

            <Link className="si-forgot p" style={at(440, 449)} to="/forgot-password"><Fit w={221}>Forgot your password?</Fit></Link>

            <button className="si-submit p" style={at(48, 505, 614, 69)} type="submit" disabled={busy} aria-busy={busy}>
              {busy ? <>Signing In…<LoaderCircle className="si-spin" aria-hidden /></> : <>Sign In<ArrowRight aria-hidden /></>}
            </button>
          </form>

          <div className="si-or p" style={at(48, 604, 614, 30)} role="separator" aria-label="or"><span>or</span></div>
          <Link className="si-request p" style={at(48, 661, 614, 69)} to="/request-access"><UserPlus aria-hidden strokeWidth={1.8} /><Fit w={285}>Request Research Access</Fit></Link>
          <p className="si-new p" style={at(0, 760, 709)}>
            <Fit w={474}>New to ResistMap? <Link to="/request-access">Request Access</Link> to join our</Fit>{' '}<br />
            <Fit w={215}>research community.</Fit>
          </p>
        </section>
        <p className="si-research"><Info aria-hidden />Research use only • Not intended for clinical decisions.</p>
      </div>
    </div>
  )
}
