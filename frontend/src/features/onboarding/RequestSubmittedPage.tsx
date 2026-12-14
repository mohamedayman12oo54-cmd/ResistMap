import { useEffect, useRef } from 'react'
import { ArrowRight, Check, Clock, Info, Mail } from 'lucide-react'
import { Link, useLocation } from 'react-router'
import BrandLogo from '../public-site/components/BrandLogo'
import documentArt from '../../assets/auth/submitted-document.webp'
import { at, Fit, useFit } from '../auth/fit'
import './request-submitted.css'

const STEPS = [
  { Icon: Check, cx: 954, lines: ['Request', 'received'], widths: [86, 90] },
  { Icon: Clock, cx: 1186, lines: ['Access', 'review'], widths: [74, 68] },
  { Icon: Mail, cx: 1417, lines: ['Decision', 'notification'], widths: [90, 119] },
]

export default function RequestSubmittedPage() {
  // Success is shown only when the verification step confirmed it (router state),
  // Opening the URL directly must not claim a request exists.
  const state = useLocation().state as { verified?: boolean } | null
  const confirmed = state?.verified === true
  const page = useRef<HTMLElement>(null)
  useFit(page)
  useEffect(() => { document.title = `${confirmed ? 'Request Submitted' : 'Request Status'} | ResistMap` }, [confirmed])

  return (
    <main className="rs" ref={page}>
      <div className="rs-stage">
        <Link className="rs-brand p" style={at(66, 24, 296, 66)} to="/" aria-label="ResistMap home"><BrandLogo /></Link>
        <i className="rs-accent p" style={at(66, 101, 89, 4)} aria-hidden />
        <p className="rs-desc p" style={at(66, 119)}><Fit w={420}>Antimicrobial Resistance Research Platform</Fit></p>
        <p className="rs-head p" style={at(68, 165)}>
          <Fit w={418}>Your research</Fit>{' '}<br /><span className="accent"><Fit w={590}>journey starts here.</Fit></span>
        </p>
        <p className="rs-text p" style={at(65, 342)}>
          {confirmed ? <>
            <Fit w={429}>Your request is ready for review. We will</Fit>{' '}<br />
            <Fit w={407}>notify you when a decision is available.</Fit>
          </> : <>
            <Fit w={429}>Request access to a research-focused</Fit>{' '}<br />
            <Fit w={407}>environment for AMR evidence work.</Fit>
          </>}
        </p>

        <section className="rs-card" aria-labelledby="rs-title">
          <div className="rs-surface p" style={at(729, 23, 912, 888)} aria-hidden />
          <img className="rs-art p" style={at(1005, 30, 340, 210)} src={documentArt} alt="" width={340} height={210} />

          {confirmed ? <>
            <h1 className="p" style={at(903, 237)} id="rs-title"><Fit w={566}>Request submitted</Fit></h1>
            <p className="rs-sub">
              <span className="p" style={at(862, 313)}><Fit w={647}>Your email has been verified and your research access</Fit></span>{' '}
              <span className="p" style={at(1034, 342)}><Fit w={297}>request has been received.</Fit></span>
            </p>
            <p className="rs-status p" style={at(1018, 390, 336, 58)}><Clock aria-hidden strokeWidth={1.8} /><Fit w={180}>Pending Review</Fit></p>

            <h2 className="p" style={at(864, 471, 644)}><Fit w={265}>What happens next?</Fit></h2>
            <ol className="rs-steps">
              {STEPS.map(({ Icon, cx, lines, widths }, i) => (
                <li key={lines[0]} data-done={i === 0}>
                  <span className="rs-dot p" style={at(cx - 26, 515, 52, 52)}><Icon aria-hidden strokeWidth={i === 0 ? 2.6 : 1.8} /></span>
                  <span className="rs-label p" style={at(cx - 90, 573, 180)}>
                    <Fit w={widths[0]}>{lines[0]}</Fit>{' '}<br /><Fit w={widths[1]}>{lines[1]}</Fit>
                  </span>
                  {i < 2 && <i className="rs-line p" style={at(cx + 39, 540, 154, 2)} aria-hidden />}
                </li>
              ))}
            </ol>

            <p className="rs-note p" style={at(823, 652, 726, 53)}><Info aria-hidden /><Fit w={502}>Submitting a request does not grant research access.</Fit></p>
          </> : <>
            <h1 className="p" style={at(903, 237)} id="rs-title"><Fit w={566}>No request to show</Fit></h1>
            <p className="rs-sub p" style={at(862, 320, 647)}>
              We couldn’t confirm a submitted request in this session. Start from Request Access.
            </p>
            <Link className="rs-restart p" style={at(1018, 420, 336)} to="/request-access">Go to Request Access</Link>
          </>}

          <Link className="rs-home p" style={at(784, 731, 805, 67)} to="/"><Fit w={244}>Back to Home <ArrowRight aria-hidden /></Fit></Link>
          <Link className="rs-signin p" style={at(783, 814, 807, 67)} to="/sign-in"><Fit w={90}>Sign In</Fit></Link>
        </section>
      </div>
    </main>
  )
}
