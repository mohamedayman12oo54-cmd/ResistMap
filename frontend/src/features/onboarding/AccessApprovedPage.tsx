import { useEffect, useRef } from 'react'
import { ArrowLeft, ArrowRight, Check, CircleCheck, Info, Lock } from 'lucide-react'
import { Link, useLocation } from 'react-router'
import BrandLogo from '../public-site/components/BrandLogo'
import shieldArt from '../../assets/auth/approved-shield.webp'
import { at, Fit, useFit } from '../auth/fit'
import './access-approved.css'

type StepState = 'done' | 'next'

// Positions are on the 1672 x 941 reference. `line` is the connector that follows the step.
const STEPS: { Icon: typeof Check; state: StepState; cx: number; lines: [string, string]; widths: [number, number]; line?: [number, number] }[] = [
  { Icon: Check, state: 'done', cx: 924, lines: ['Request', 'received'], widths: [89, 92], line: [962, 181] },
  { Icon: Check, state: 'done', cx: 1182, lines: ['Access', 'approved'], widths: [76, 102], line: [1222, 186] },
  { Icon: Lock, state: 'next', cx: 1450, lines: ['Account', 'activation'], widths: [89, 109] },
]

export default function AccessApprovedPage() {
  // The approved state is shown only when the sign-in step reported it (router state),
  // Opening the URL directly must not claim an approval exists.
  const state = useLocation().state as { approved?: boolean } | null
  const confirmed = state?.approved === true
  const page = useRef<HTMLElement>(null)
  useFit(page)
  useEffect(() => { document.title = `${confirmed ? 'Access Approved' : 'Request Status'} | ResistMap` }, [confirmed])

  return (
    <main className="ap" ref={page}>
      <div className="ap-stage">
        <Link className="ap-brand p" style={at(66, 24, 296, 66)} to="/" aria-label="ResistMap home"><BrandLogo /></Link>
        <i className="ap-accent p" style={at(66, 101, 89, 4)} aria-hidden />
        <p className="ap-desc p" style={at(66, 119)}><Fit w={421}>Antimicrobial Resistance Research Platform</Fit></p>
        {confirmed ? <>
          <p className="ap-head p" style={at(68, 174)}>
            <Fit w={581}>Your next chapter.</Fit>{' '}<br /><span className="accent"><Fit w={560}>Research awaits.</Fit></span>
          </p>
          <p className="ap-text p" data-lines="3" style={at(65, 358)}>
            <Fit w={436}>Your access request has been approved.</Fit>{' '}<br />
            <Fit w={326}>Set your password to activate</Fit>{' '}<br />
            <Fit w={154}>your account.</Fit>
          </p>
        </> : <>
          <p className="ap-head p" style={at(68, 165)}>
            <Fit w={418}>Your research</Fit>{' '}<br /><span className="accent"><Fit w={590}>journey starts here.</Fit></span>
          </p>
          <p className="ap-text p" style={at(65, 342)}>
            <Fit w={429}>Request access to a research-focused</Fit>{' '}<br />
            <Fit w={407}>environment for AMR evidence work.</Fit>
          </p>
        </>}

        <section className="ap-card" aria-labelledby="ap-title">
          <div className="ap-surface p" style={at(725, 21, 920, 891)} aria-hidden />

          {confirmed ? <>
            <img className="ap-art p" style={at(975, 28, 420, 240)} src={shieldArt} alt="" width={420} height={240} />
            <h1 className="p" style={at(840, 260)} id="ap-title"><Fit w={691}>Access request approved</Fit></h1>
            <p className="ap-sub">
              <span className="p" style={at(876, 339.5)}><Fit w={618}>Your research access request has been approved.</Fit></span>{' '}<br />
              <span className="p" style={at(923, 370.5)}><Fit w={526}>Complete your account setup to continue.</Fit></span>
            </p>
            <p className="ap-status p" style={at(1023, 419, 303, 58)}><CircleCheck aria-hidden strokeWidth={1.8} /><Fit w={121}>Approved</Fit></p>

            <ol className="ap-steps">
              {STEPS.map(({ Icon, state: st, cx, lines, widths, line }, i) => (
                <li key={lines[0]} data-state={st}>
                  <span className="ap-dot p" style={at(cx - 27.5, 502, 55, 55)}><Icon aria-hidden strokeWidth={st === 'done' ? 2.2 : 1.55} /></span>
                  <span className="ap-label p" style={at(cx - 89, 563.5, 180)}>
                    <Fit w={widths[0]}>{lines[0]}</Fit>{' '}<br /><Fit w={widths[1]}>{lines[1]}</Fit>
                  </span>
                  {line && <i className="ap-line p" data-from={i} style={at(line[0], 528, line[1], 3)} aria-hidden />}
                </li>
              ))}
            </ol>

            <p className="ap-note p" style={at(787, 640, 798, 58)}>
              <Info aria-hidden strokeWidth={1.8} />
              <span className="ap-note-text"><Fit w={612}>Research access remains subject to your assigned permissions.</Fit></span>
            </p>

            {/* Carries router state so the Set Password page (UI-11) knows the approval step was reached. */}
            <Link className="ap-cta p" style={at(785, 726, 803, 65)} to="/set-password" state={{ approved: true }}><Fit w={243}>Set Your Password</Fit><ArrowRight aria-hidden strokeWidth={1.6} /></Link>
          </> : <>
            <h1 className="p" style={at(928, 221.5)} id="ap-title"><Fit w={510}>No request to show</Fit></h1>
            <p className="ap-sub p" style={at(885, 316, 596)}>
              We couldn’t confirm an approved request in this session. Start from Request Access.
            </p>
            <Link className="ap-restart p" style={at(1010, 420, 346)} to="/request-access">Go to Request Access</Link>
          </>}

          <i className="ap-rule p" style={at(787, 824, 800, 2)} aria-hidden />
          <Link className="ap-home p" style={at(788, 846, 260, 32)} to="/"><ArrowLeft aria-hidden strokeWidth={2.2} /><Fit w={140}>Back to Home</Fit></Link>
        </section>
      </div>
    </main>
  )
}
