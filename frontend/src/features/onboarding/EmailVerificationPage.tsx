import { useEffect, useRef, useState, type FormEvent, type MouseEvent } from 'react'
import { ArrowLeft, ArrowRight, CircleAlert, Info, Mail } from 'lucide-react'
import { Link, useLocation } from 'react-router'
import BrandLogo from '../public-site/components/BrandLogo'
import envelope from '../../assets/auth/verify-envelope.webp'
import { at, Fit, useFit } from '../auth/fit'
import './email-verification.css'

/** Proposed format. Confirm the length and character set with the backend contract. */
const LENGTH = 6
const UNAVAILABLE = 'Email verification is temporarily unavailable. Please try again later.'
const mask = (email: string) => `${email[0]}••••${email.slice(email.lastIndexOf('@'))}`

function validate(code: string) {
  if (!code) return 'Please enter your verification code.'
  if (!/^\d+$/.test(code)) return 'Please enter a valid verification code.'
  return code.length < LENGTH ? 'Please enter the complete verification code.' : ''
}

export default function EmailVerificationPage() {
  // The address arrives in router state (never in the URL or browser storage).
  // The synthetic example exists only in the development preview.
  const state = useLocation().state as { email?: string } | null
  const email = state?.email ?? ''
  const [code, setCode] = useState('')
  const [error, setError] = useState('')
  const [invalid, setInvalid] = useState(false)
  const [focused, setFocused] = useState(false)
  const [caret, setCaret] = useState(0)
  const input = useRef<HTMLInputElement>(null)
  const page = useRef<HTMLElement>(null)
  useFit(page)
  useEffect(() => { document.title = 'Verify Your Email | ResistMap' }, [])

  const active = Math.min(caret, LENGTH - 1)

  function onSubmit(e: FormEvent) {
    e.preventDefault()
    const problem = validate(code)
    setInvalid(!!problem)
    // No verification endpoint exists yet: never accept a code or simulate success.
    setError(problem || UNAVAILABLE)
    if (problem) input.current?.focus()
  }

  /** Clicking a box selects its digit, so one digit can be corrected on its own. */
  function onPick(e: MouseEvent<HTMLInputElement>) {
    e.preventDefault()
    const box = e.currentTarget.getBoundingClientRect()
    const i = Math.min(Math.floor(((e.clientX - box.left) / box.width) * LENGTH), code.length)
    e.currentTarget.focus()
    e.currentTarget.setSelectionRange(i, Math.min(i + 1, code.length))
    setCaret(i)
  }

  return (
    <main className="ev" ref={page}>
      <div className="ev-stage">
        <Link className="ev-brand p" style={at(66, 24, 296, 66)} to="/" aria-label="ResistMap home"><BrandLogo /></Link>
        <i className="ev-accent p" style={at(66, 101, 89, 4)} aria-hidden />
        <p className="ev-desc p" style={at(66, 119)}><Fit w={420}>Antimicrobial Resistance Research Platform</Fit></p>
        <p className="ev-head p" style={at(68, 165)}>
          <Fit w={494}>One step closer.</Fit>{' '}<br /><span className="accent"><Fit w={566}>Verify your email.</Fit></span>
        </p>
        <p className="ev-text p" style={at(65, 342)}>
          <Fit w={429}>Confirm your email address to continue</Fit>{' '}<br />
          <Fit w={377}>with your research access request.</Fit>
        </p>

        <section className="ev-card" aria-labelledby="ev-title">
          <div className="ev-surface p" style={at(729, 24, 912, 887)} aria-hidden />
          <img className="ev-art p" style={at(985, 52, 362, 182)} src={envelope} alt="" width={362} height={182} />
          <h1 className="p" style={at(938, 232)} id="ev-title"><Fit w={497}>Verify your email</Fit></h1>

          {email ? <>
            <p className="ev-sub p" style={at(872, 313)} id="ev-help"><Fit w={628}>Enter the verification code sent to your email address.</Fit></p>
            <p className="ev-mail p" style={at(995, 362, 383, 55)}><Mail aria-hidden strokeWidth={1.8} /><Fit w={223}>{mask(email)}</Fit></p>
          </> : <p className="ev-sub ev-missing p" style={at(813, 320, 746)} id="ev-help">
            Your verification request is unavailable. Please return to Request Access to continue.
          </p>}

          <form onSubmit={onSubmit} noValidate>
            <div className="ev-code p" style={at(900, 446, 577, 80)} data-invalid={invalid}>
              {Array.from({ length: LENGTH }, (_, i) => (
                <span key={i} aria-hidden className={focused && i === active ? 'on' : ''}>{code[i] ?? ''}</span>
              ))}
              <input ref={input} inputMode="numeric" autoComplete="one-time-code" name="code" spellCheck={false}
                aria-label="Email verification code" aria-invalid={invalid} aria-describedby={error ? 'ev-help ev-error' : 'ev-help'}
                disabled={!email} value={code} onMouseDown={onPick}
                onFocus={() => setFocused(true)} onBlur={() => setFocused(false)}
                onSelect={(e) => setCaret(e.currentTarget.selectionStart ?? 0)}
                onChange={(e) => {
                  // accept pasted "123 456" or "123-456"; leading zeroes stay (it is a string)
                  setCode(e.target.value.replace(/[\s-]/g, '').slice(0, LENGTH))
                  setError(''); setInvalid(false)
                }} />
            </div>
            <p className="ev-error p" style={at(813, 532, 746)} id="ev-error" role="alert">
              {error && <><CircleAlert aria-hidden />{error}</>}
            </p>
            <button className="ev-submit p" style={at(813, 557, 746, 66)} type="submit" disabled={!email}>
              <Fit w={204}>Verify Email <ArrowRight aria-hidden /></Fit>
            </button>
          </form>

          <p className="ev-resend p" style={at(991, 641)}>
            <Fit w={389}>Didn’t receive the code? <button type="button" disabled={!email} onClick={() => { setInvalid(false); setError(UNAVAILABLE) }}>Resend code</button></Fit>
          </p>
          <Link className="ev-change p" style={at(1080, 690)} to="/request-access"><Fit w={208}>Change email address</Fit></Link>
          <p className="ev-note p" style={at(777, 743, 824, 52)}>
            <Info aria-hidden /><Fit w={710}>Email verification does not grant research access. Your request is subject to review.</Fit>
          </p>
          <i className="ev-rule p" style={at(777, 823, 824, 1)} aria-hidden />
          <Link className="ev-back p" style={at(780, 845)} to="/request-access"><Fit w={260}><ArrowLeft aria-hidden /> Back to Request Access</Fit></Link>
        </section>
      </div>
    </main>
  )
}
