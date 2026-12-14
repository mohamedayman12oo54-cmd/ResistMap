import { ArrowRight, CirclePlay, Dna, FlaskConical, Layers, Scale, ShieldCheck, User, UserCheck, Waypoints } from 'lucide-react'
import type { ReactNode } from 'react'
import { Link } from 'react-router'
import SectionIntro from '../platform/components/SectionIntro'
import heroArt from '../../assets/platform/platform-hero.webp'
import amrArt from '../../assets/scientific/main-art-mobile.webp'
import ctaDna from '../../assets/platform/cta-dna.webp'
import ctaBacterium from '../../assets/platform/cta-bacterium.webp'
import '../platform/styles/platform.css'
import './research.css'

const art = import.meta.glob('../../assets/research/*.webp', { eager: true, import: 'default' }) as Record<string, string>
const img = (n: string) => art[`../../assets/research/${n}.webp`]

const principles: [ReactNode, string, string][] = [
  [<ShieldCheck key="ShieldCheck" />, 'Source Fidelity', 'Original evidence remains distinguishable from derived information and interpretations.'],
  [<Waypoints key="Waypoints" />, 'Evidence Traceability', 'Research information remains connected to its documented source context.'],
  [<Scale key="Scale" />, 'Scientific Uncertainty', 'Missing, conflicting, and ambiguous evidence is not treated as certainty.'],
  [<UserCheck key="UserCheck" />, 'Human Review', 'Scientific interpretations remain subject to appropriate human expertise.'],
]
const audience: [string, string, string][] = [
  ['p1', 'Microbiologists', 'Explore laboratory observations and their reported scientific context.'],
  ['p2', 'Bioinformatics Researchers', 'Investigate genomic information and potential reported identifier relationships.'],
  ['p3', 'AMR Researchers', 'Organize and review evidence around antimicrobial resistance research questions.'],
  ['p4', 'Academic Research Teams', 'Support structured investigation and evidence-focused scientific discussion.'],
]
const stages: [string, string, string][] = [
  ['Source-Reported Evidence', 'Laboratory observations, reported identifiers, and information from sources.', 'glass1'],
  ['Research Investigation', 'Examination of available evidence, potential relationships, and context.', 'glass2'],
  ['Scientific Interpretation', 'Research interpretations that remain subject to uncertainty and review.', 'glass3'],
]

const focus: [string, ReactNode, string, string][] = [
  ['lab', <FlaskConical key="FlaskConical" />, 'Laboratory Observations', 'Review source-reported laboratory findings, including antimicrobial susceptibility observations and their documented context.'],
  ['genomic', <Dna key="Dna" />, 'Genomic Records', 'Investigate genomic information and reported identifiers relevant to AMR research questions.'],
  ['docs', <Layers key="Layers" />, 'Source Provenance', 'Keep research information connected to its documented source, reported context, and available provenance.'],
]

export default function ResearchPage() {
  return <div className="pf rsch">
    <section id="research-hero" className="pf-hero">
      <img className="pf-hero-art" src={heroArt} alt="" width={1632} height={744} fetchPriority="high" />
      <div className="pf-hero-copy">
        <p className="pf-pill"><FlaskConical aria-hidden size={20} />ANTIMICROBIAL RESISTANCE RESEARCH</p>
        <h1><span>Evidence first.</span><span>Interpretation with care.</span></h1>
        <p className="pf-lead">A research-focused approach to exploring antimicrobial resistance evidence, understanding its context, and preserving scientific transparency.</p>
        <div className="pf-actions">
          <a className="btn solid pf-btn" href="#research-focus">Explore Research Areas<ArrowRight aria-hidden size={22} /></a>
          <a className="btn pf-btn pf-ghost" href="#scientific-principles"><CirclePlay aria-hidden size={22} />Our Scientific Principles</a>
        </div>
      </div>
    </section>

    <section id="amr-research" className="pf-wrap pf-connected">
      <div className="pf-connected-copy">
        <p className="pf-eyebrow"><i aria-hidden />THE RESEARCH CHALLENGE</p>
        <h2 className="pf-h2-lg">Understanding antimicrobial resistance.</h2>
        <p>Antimicrobial resistance occurs when microorganisms no longer respond effectively to antimicrobial medicines.</p>
        <p>Investigating resistance involves examining information from laboratory observations, genomic records, and scientific sources while accounting for differences in methods, context, and available evidence.</p>
        <p>ResistMap is designed to support structured investigation of this information without replacing scientific expertise or laboratory validation.</p>
      </div>
      <img className="rs-amr-art" src={amrArt} alt="" loading="lazy" />
    </section>

    <section id="research-focus" className="pf-wrap rs-sec">
      <SectionIntro eyebrow="RESEARCH FOCUS" title="Different evidence. A clearer research perspective.">Key areas that guide evidence exploration and scientific investigation within ResistMap.</SectionIntro>
      <div className="rs-focus">{focus.map(([n, icon, t, d]) => <article key={n} className="rs-card">
        <img src={img(n)} alt="" loading="lazy" />
        <div><span className="pf-tile" aria-hidden>{icon}</span><h3>{t}</h3><p>{d}</p></div>
      </article>)}</div>
    </section>

    <section id="evidence-interpretation" className="pf-wrap rs-sec">
      <SectionIntro eyebrow="EVIDENCE AND INTERPRETATION" title="Evidence is not the same as interpretation.">Responsible research requires maintaining a clear distinction between original observations, potential relationships, and scientific interpretations.</SectionIntro>
      <ol className="rs-stages">{stages.map(([t, d, g]) => <li key={g} className={`rs-card ${g}`}><img src={img(g)} alt="" loading="lazy" /><h3>{t}</h3><p>{d}</p></li>)}</ol>
    </section>

    <section id="scientific-principles" className="pf-wrap rs-sec">
      <div className="rs-principles">
        <header><p className="pf-eyebrow"><i aria-hidden />SCIENTIFIC PRINCIPLES</p><h2>Built around scientific responsibility.</h2></header>
        {principles.map(([icon, t, d]) => <article key={t}><span aria-hidden>{icon}</span><h3>{t}</h3><p>{d}</p></article>)}
      </div>
    </section>

    <section id="research-community" className="pf-wrap rs-sec">
      <SectionIntro eyebrow="RESEARCH COMMUNITY" title="Designed for the AMR research community.">Supporting different research perspectives across antimicrobial resistance investigation and evidence review.</SectionIntro>
      <div className="rs-people">{audience.map(([p, t, d]) => <article key={p} className="rs-card"><img src={img(p)} alt="" loading="lazy" /><h3>{t}</h3><p>{d}</p></article>)}</div>
    </section>

    <section id="scientific-limitations" className="pf-wrap rs-sec"><div className="pf-notice"><ShieldCheck aria-hidden size={56} strokeWidth={1.4} /><i aria-hidden /><div><h2>Responsible interpretation matters.</h2><p>Research evidence may be incomplete, ambiguous, or conflicting. ResistMap is intended for research and scientific evidence exploration, not clinical diagnosis, patient-specific recommendations, or treatment decisions.</p></div></div></section>

    <section className="pf-wrap"><div className="pf-cta">
      <img className="l" src={ctaDna} alt="" loading="lazy" /><img className="r" src={ctaBacterium} alt="" loading="lazy" />
      <h2>Research with context. Investigate with clarity.</h2>
      <p>Explore the ResistMap approach to antimicrobial resistance evidence and transparent scientific investigation.</p>
      <div className="pf-cta-actions"><Link className="pf-cta-primary" to="/platform"><Layers aria-hidden size={22} />Explore the Platform</Link><Link className="pf-cta-ghost" to="/login"><User aria-hidden size={22} />Sign In</Link></div>
    </div></section>
  </div>
}
