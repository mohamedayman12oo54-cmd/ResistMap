import { useEffect, useMemo, useRef, useState, type FormEvent, type ReactNode } from 'react'
import { ArrowLeft, ArrowRight, AtSign, ChevronDown, CircleAlert, FileText, FlaskConical, Info, Landmark, Mail, MapPin, User, UserPlus } from 'lucide-react'
import { Link } from 'react-router'
import BrandLogo from '../public-site/components/BrandLogo'
import { at, Fit, useFit } from '../auth/fit'
import { RequestDraft } from '../auth/pages/ForgotPasswordPage'
import './request-access.css'

const BACKGROUNDS = ['Microbiologist', 'Bioinformatics Researcher', 'AMR Researcher', 'Academic Researcher', 'Laboratory Researcher', 'Research Student', 'Independent Researcher', 'Other']
const ERRORS: Record<string, string> = {
  firstName: 'Please enter your first name.', lastName: 'Please enter your last name.',
  email: 'Please enter your email address.', username: 'Please choose a username.',
  country: 'Please select your country.', background: 'Please select your research background.',
  purpose: 'Please describe your intended research use.',
  acknowledged: 'Please acknowledge the research-use limitation before continuing.',
}
type Control = HTMLInputElement | HTMLSelectElement | HTMLTextAreaElement

function check(el: Control) {
  if (!el.required) return ''
  if (el instanceof HTMLInputElement && el.type === 'checkbox') return el.checked ? '' : ERRORS[el.name]
  if (!el.value.trim()) return ERRORS[el.name]
  return el.type === 'email' && !el.validity.valid ? 'Please enter a valid email address.' : ''
}

function countryNames() {
  try {
    const names = new Intl.DisplayNames(['en'], { type: 'region', fallback: 'none' })
    const A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    const skip = ['EU', 'EZ', 'UN', 'QO', 'XA', 'XB', 'ZZ']
    const all = [...A].flatMap((a) => [...A].map((b) => a + b)).filter((c) => !skip.includes(c))
    return [...new Set(all.map((c) => names.of(c)).filter((n): n is string => !!n))].sort()
  } catch { return [] }
}

export default function RequestAccessPage() {
  const [errors, setErrors] = useState<Record<string, string>>({})
  const [draft, setDraft] = useState('')
  const [notice, setNotice] = useState('')
  const [background, setBackground] = useState('')
  const form = useRef<HTMLFormElement>(null)
  const page = useRef<HTMLElement>(null)
  const countries = useMemo(() => countryNames(), [])
  useEffect(() => { document.title = 'Request Research Access | ResistMap' }, [])

  useFit(page)

  const validate = (el: Control) => setErrors((p) => ({ ...p, [el.name]: check(el) }))
  const bind = (name: string) => ({
    id: name, name, required: name !== 'institution',
    'aria-invalid': !!errors[name], 'aria-describedby': errors[name] ? `${name}-err` : undefined,
    onBlur: (e: { currentTarget: Control }) => validate(e.currentTarget),
    onChange: (e: { currentTarget: Control }) => { setNotice(''); if (errors[name]) validate(e.currentTarget) },
  })
  const error = (name: string, x: number, y: number) =>
    errors[name] ? <p className="ra-err p" id={`${name}-err`} style={at(x, y)}>{errors[name]}</p> : null

  type Field = { name: string; label: string; w: number; x: number; y: number; box: [number, number, number, number]; icon: ReactNode; control: ReactNode; wide?: boolean }
  const field = ({ name, label, w, x, y, box, icon, control, wide }: Field) => (
    <div className={`ra-field${wide ? ' wide' : ''}`}>
      <label className="p ra-label" htmlFor={name} style={at(x, y)}>
        <Fit w={w}>{label} {name === 'institution' ? <small>(Optional)</small> : <b aria-hidden>*</b>}</Fit>
      </label>
      <div className="ra-box p" data-name={name} data-invalid={!!errors[name]} style={at(...box)}>{icon}{control}</div>
      {error(name, box[0] + 20, box[1] + box[3] + 1)}
    </div>
  )

  function onSubmit(e: FormEvent) {
    e.preventDefault()
    const controls = Array.from(form.current!.elements).filter((el): el is Control => 'name' in el && !!(el as Control).name)
    const next = Object.fromEntries(controls.map((el) => [el.name, check(el)]))
    setErrors(next)
    const first = controls.find((el) => next[el.name])
    if (first) {
      setNotice('Please review the highlighted fields and try again.')
      first.focus()
      return
    }
    setNotice('')
    const details = controls.map(el => {
      if (el.name === 'acknowledged') return 'Research use only: acknowledged'
      const label = el.name.replace(/([A-Z])/g, ' $1').toLowerCase()
      return label[0].toUpperCase() + label.slice(1) + ': ' + (el.value.trim() || 'Not provided')
    })
    setDraft(['Subject: ResistMap access request', '', 'Please review my request for access.', ...details].join('\n'))
  }

  return (
    <main className="ra" ref={page}>
      {draft && <RequestDraft text={draft} close={() => setDraft('')}/>}
      <div className="ra-stage">
        <Link className="ra-brand p" style={at(66, 24, 296, 66)} to="/" aria-label="ResistMap home"><BrandLogo /></Link>
        <div className="ra-intro">
          <i className="p" style={at(66, 101, 89, 4)} aria-hidden />
          <p className="ra-desc p" style={at(66, 119)}><Fit w={420}>Antimicrobial Resistance Research Platform</Fit></p>
          <p className="ra-head p" style={at(64, 165)}><Fit w={362}>Begin your</Fit><br /><span className="accent"><Fit w={552}>research journey.</Fit></span></p>
          <p className="ra-text p" style={at(65, 342)}>
            <Fit w={412}>Request access to a research-focused</Fit>{' '}<br />
            <Fit w={329}>environment for AMR evidence</Fit>{' '}<br />
            <Fit w={125}>exploration.</Fit>
          </p>
        </div>

        <section className="ra-card p" style={at(698, 21, 950, 896)} aria-labelledby="ra-title" />
        <header>
          <span className="ra-badge p" style={at(763, 40, 81, 79)} aria-hidden><UserPlus strokeWidth={1.6} /></span>
          <div>
            <h1 id="ra-title" className="p" style={at(866, 28)}><Fit w={564}>Request Research Access</Fit></h1>
            <p className="ra-sub p" style={at(867, 90)}><Fit w={589}>Tell us about yourself and your intended research use.</Fit></p>
          </div>
        </header>

        <form ref={form} onSubmit={onSubmit} noValidate>
          {field({ name: 'firstName', label: 'First Name', w: 110, x: 750, y: 143, box: [749, 173, 421, 47], icon: <User />,
            control: <input {...bind('firstName')} autoComplete="given-name" placeholder="Enter your first name" /> })}
          {field({ name: 'lastName', label: 'Last Name', w: 108, x: 1199, y: 143, box: [1197, 174, 409, 47], icon: <User />,
            control: <input {...bind('lastName')} autoComplete="family-name" placeholder="Enter your last name" /> })}
          {field({ name: 'email', label: 'Professional Email', w: 175, x: 750, y: 234, box: [749, 267, 424, 47], icon: <Mail />,
            control: <input {...bind('email')} type="email" autoComplete="email" placeholder="Enter your professional email" /> })}
          {field({ name: 'username', label: 'Username', w: 109, x: 1199, y: 234, box: [1198, 266, 410, 47], icon: <AtSign />,
            control: <input {...bind('username')} autoComplete="username" autoCapitalize="none" spellCheck={false} placeholder="Choose a username" /> })}
          {field({ name: 'institution', label: 'Institution / Organization', w: 302, x: 750, y: 328, box: [749, 358, 425, 47], icon: <Landmark />,
            control: <input {...bind('institution')} autoComplete="organization" placeholder="Enter your institution or organization" /> })}
          {field({ name: 'country', label: 'Country', w: 86, x: 1199, y: 328, box: [1198, 358, 410, 47], icon: <MapPin className="red" />,
            control: <><input {...bind('country')} list="ra-countries" autoComplete="country-name" placeholder="Enter your country" />
              <datalist id="ra-countries">{countries.map((c) => <option key={c} value={c} />)}</datalist></> })}
          {field({ name: 'background', label: 'Research Background', w: 210, x: 750, y: 420, box: [749, 450, 859, 47], icon: <FlaskConical />, wide: true,
            control: <>
              <select {...bind('background')} value={background} onChange={(e) => { setBackground(e.target.value); setNotice(''); if (errors.background) validate(e.currentTarget) }}>
                <option value="" disabled>Select your research background</option>
                {BACKGROUNDS.map((b) => <option key={b}>{b}</option>)}
              </select><ChevronDown className="chev" /></> })}
          {field({ name: 'purpose', label: 'Research Purpose', w: 177, x: 750, y: 512, box: [750, 542, 857, 97], icon: <FileText />, wide: true,
            control: <textarea {...bind('purpose')} aria-describedby={errors.purpose ? 'purpose-err purpose-help' : 'purpose-help'} placeholder="Briefly describe your intended research use of ResistMap..." /> })}
          <p className={`ra-help p${errors.purpose ? ' sr-only' : ''}`} id="purpose-help" style={at(770, 640)}>
            Do not include patient information, confidential research data, or sensitive personal details.
          </p>

          <div className="wide">
            <label className="ra-ack p" style={at(762, 653, 620, 30)}>
              <input type="checkbox" {...bind('acknowledged')} />
              <Fit w={565}>I understand that ResistMap is intended for research use only. <b aria-hidden>*</b></Fit>
            </label>
            {error('acknowledged', 805, 682)}
          </div>

          <p className={`ra-note wide p${notice ? ' is-alert' : ''}`} style={at(750, 698, 858, 46)} role="status">
            {notice ? <CircleAlert aria-hidden /> : <Info aria-hidden />}
            {notice || <Fit w={299}>Prepare a draft for your administrator.</Fit>}
          </p>
          <button className="ra-submit wide p" style={at(750, 766, 858, 59)} type="submit">
            <Fit w={301}>Prepare Access Request <ArrowRight aria-hidden /></Fit>
          </button>
        </form>

        <footer>
          <i className="ra-rule p" style={at(750, 843, 858, 1)} aria-hidden />
          <Link className="ra-home p" style={at(752, 860)} to="/"><Fit w={149}><ArrowLeft aria-hidden /> Back to Home</Fit></Link>
          <p className="p" style={at(1307, 860)}><Fit w={285}>Already have an account? <Link to="/sign-in">Sign In</Link></Fit></p>
        </footer>
      </div>
    </main>
  )
}

