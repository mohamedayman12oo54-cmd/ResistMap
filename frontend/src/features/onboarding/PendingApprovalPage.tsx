import { useEffect, useRef } from 'react'
import { ArrowRight, Check, Clock, Info, Mail, RefreshCw } from 'lucide-react'
import { Link } from 'react-router'
import BrandLogo from '../public-site/components/BrandLogo'
import hourglassArt from '../../assets/auth/pending-hourglass.webp'
import { at, Fit, useFit } from '../auth/fit'
import './pending-approval.css'

type StepState = 'done' | 'current' | 'next'

// Positions are on the 1672 x 941 reference. `line` is the connector that follows the step.
const STEPS: { Icon: typeof Check; state: StepState; cx: number; lines: [string, string]; widths: [number, number]; line?: [number, number] }[] = [
  { Icon: Check, state: 'done', cx: 919, lines: ['Request', 'received'], widths: [88, 90], line: [958, 187] },
  { Icon: Clock, state: 'current', cx: 1185, lines: ['Access', 'review'], widths: [77, 71], line: [1228, 187] },
  { Icon: Mail, state: 'next', cx: 1454, lines: ['Decision', 'notification'], widths: [86, 116] },
]

export default function PendingApprovalPage({notice,refresh,leave}:{notice:string;refresh:()=>void;leave:()=>void}) {
  const page=useRef<HTMLElement>(null)
  useFit(page)
  useEffect(()=>{document.title='Pending Approval | ResistMap'},[])

  return (
    <main className="pa" ref={page}>
      <div className="pa-stage">
        <Link className="pa-brand p" style={at(66, 24, 296, 66)} to="/" aria-label="ResistMap home"><BrandLogo /></Link>
        <i className="pa-accent p" style={at(66, 101, 89, 4)} aria-hidden />
        <p className="pa-desc p" style={at(66, 119)}><Fit w={421}>Antimicrobial Resistance Research Platform</Fit></p>
        
          <p className="pa-head p" style={at(66, 165)}>
            <Fit w={476}>Your request is</Fit>{' '}<br /><span className="accent"><Fit w={489}>under review.</Fit></span>
          </p>
          <p className="pa-text p" data-lines="3" style={at(65, 345)}>
            <Fit w={444}>Thank you for your interest in ResistMap.</Fit>{' '}<br />
            <Fit w={436}>Your research access request is awaiting</Fit>{' '}<br />
            <Fit w={114}>a decision.</Fit>
          </p>
        <section className="pa-card" aria-labelledby="pa-title">
          <div className="pa-surface p" style={at(725, 21, 920, 891)} aria-hidden />

          
            <img className="pa-art p" style={at(940, 26, 470, 230)} src={hourglassArt} alt="" width={470} height={230} />
            <h1 className="p" style={at(928, 221.5)} id="pa-title"><Fit w={510}>Pending approval</Fit></h1>
            <p className="pa-sub">
              <span className="p" style={at(884, 298)}><Fit w={598}>We received your application. Your research access</Fit></span>{' '}
              <span className="p" style={at(1028, 328)}><Fit w={309}>request is awaiting review.</Fit></span>
            </p>
            <p className="pa-status p" style={at(1010, 377, 346, 59)}><Clock aria-hidden strokeWidth={1.4} /><Fit w={184}>Pending Review</Fit></p>

            <ol className="pa-steps">
              {STEPS.map(({ Icon, state: st, cx, lines, widths, line }, i) => (
                <li key={lines[0]} data-state={st} aria-current={st === 'current' ? 'step' : undefined}>
                  <span className="pa-dot p" style={at(cx - 26, 462, 52, 52)}><Icon aria-hidden strokeWidth={st === 'done' ? 2.2 : 1.55} /></span>
                  <span className="pa-label p" style={at(cx - 89, 520.5, 180)}>
                    <Fit w={widths[0]}>{lines[0]}</Fit>{' '}<br /><Fit w={widths[1]}>{lines[1]}</Fit>
                  </span>
                  {line && <i className="pa-line p" data-from={i} style={at(line[0], 487, line[1], 3)} aria-hidden />}
                </li>
              ))}
            </ol>

            <p className="pa-note p" style={at(794, 598, 787, 70)}>
              <Info aria-hidden strokeWidth={2} />
              <span className="pa-note-text">
                <Fit w={568}>Research access is not available until your request is approved</Fit>{' '}<br />
                <Fit w={275}>and your account is activated.</Fit>
              </span>
            </p>
            {notice && <p className="pa-notice p" style={at(794, 672, 788, 22)} role="status">{notice}</p>}
          <Link className="pa-home p" style={at(794, 695, 788, 62)} to="/"><Fit w={171}>Back to Home</Fit><ArrowRight aria-hidden strokeWidth={1.2} /></Link>
          <button className="pa-refresh p" style={at(794, 774, 788, 64)} type="button" onClick={refresh}><RefreshCw aria-hidden strokeWidth={2.4} /><span>Refresh Status</span></button>
          <i className="pa-rule p" style={at(794, 857, 788, 2)} aria-hidden />
          <p className="pa-account">
            <span className="p" style={at(982, 863.5)}><Fit w={323}>Want to switch your account?</Fit></span>{' '}
            <button type="button" className="p" style={at(1318, 863.5)} onClick={leave}>Sign Out</button>
          </p>
        </section>
      </div>
    </main>
  )
}
