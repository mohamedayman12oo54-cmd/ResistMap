import { ArrowRight, Database, FolderOpen, ShieldPlus } from 'lucide-react'
import { Link } from 'react-router'
import art from '../../../assets/scientific/main-art.webp'
import artMobile from '../../../assets/scientific/main-art-mobile.webp'
import BrandLogo from './BrandLogo'
import { v } from './units'
export default function MainScreen() {
  return <section id="home" className="m-screen">
    <picture><source media="(max-width: 820px), (max-aspect-ratio: 1/1)" srcSet={artMobile} /><img className="m-art" src={art} alt="" width={3172} height={1984} fetchPriority="high" /></picture>
    <div className="m-copy">
      <p className="m-eyebrow" style={v({ f: 19.61 })}>AMR RESEARCH PLATFORM</p>
      <h1><span style={v({y:238, f:62.36})}>Explore AMR evidence.</span> <span style={v({y:312, f:58.86})}>Understand the connections.</span> <span style={v({y:386, f:64.95})}>Research with clarity.</span> </h1>
      <p className="m-lead"><span style={v({y:455, f:20.55})}>ResistMap helps researchers explore antimicrobial resistance</span> <span style={v({y:484, f:20.26})}>evidence, review laboratory observations, and trace information</span> <span style={v({y:513, f:20.31})}>back to its sources.</span> </p>
      <a className="m-primary" href="#capabilities" style={v({ f: 20.24 })}>Explore the Platform<ArrowRight aria-hidden /></a>
      <Link className="m-secondary" to="/login" style={v({ f: 19.15 })}>Sign In</Link>
      <p className="m-note" style={v({ f: 15.91 })}><ShieldPlus aria-hidden /><b>Research use only</b> • Not intended for clinical decisions</p>
    </div>
    <div className="m-cards"><article style={v({x:170})}><span className="m-tile"><Database aria-hidden strokeWidth={1.5} /></span><h2 style={v({f:25.5})}>Evidence Exploration</h2><p><span style={v({y:86, f:18.87})}>Explore source-reported AMR</span> <span style={v({y:111, f:18.88})}>observations.</span> </p></article>
<article style={v({x:178})}><span className="m-tile"><FolderOpen aria-hidden strokeWidth={1.5} /></span><h2 style={v({f:25.34})}>Research Cases</h2><p><span style={v({y:86, f:19.05})}>Organize evidence around</span> <span style={v({y:111, f:18.78})}>research questions.</span> </p></article>
<article style={v({x:179})}><span className="m-tile"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round" aria-hidden><path d="M11 21H4V3h10l5 5v3M14 3v5h5M7.5 9h3M7.5 13h5M7.5 17h3"/><circle cx="17" cy="17" r="5"/><path d="m14.8 17 1.6 1.6 3-3"/></svg></span><h2 style={v({f:24.32})}>Review &amp; Traceability</h2><p><span style={v({y:86, f:18.91})}>Preserve provenance and</span> <span style={v({y:111, f:18.8})}>scientific uncertainty.</span> </p></article>
</div>
    <div className="m-strip"><BrandLogo /><span style={v({x:-348, f:17.13})}>Research-focused</span><span style={v({x:-59, f:17.58})}>Evidence traceability</span><span style={v({x:244, f:16.97})}>No treatment recommendations</span><i /><i /></div>
  </section>
}
