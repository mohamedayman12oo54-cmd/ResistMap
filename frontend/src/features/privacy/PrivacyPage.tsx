import { ArrowRight, CircleSlash, FileText, FlaskConical, Layers, Lock, Search, ShieldCheck, Users, Waypoints } from 'lucide-react'
import { Link } from 'react-router'
import SectionIntro from '../platform/components/SectionIntro'
import FAQAccordionItem from '../public-site/components/FAQAccordionItem'
import shield from '../../assets/privacy/shield.webp'
import keyArt from '../../assets/privacy/key.webp'
import publicArt from '../../assets/privacy/public.webp'
import protectedArt from '../../assets/privacy/protected.webp'
import dna from '../../assets/privacy/dna.webp'
import bacterium from '../../assets/privacy/bacterium.webp'
import ctaDna from '../../assets/platform/cta-dna.webp'
import ctaBacterium from '../../assets/platform/cta-bacterium.webp'
import '../platform/styles/platform.css'
import './privacy.css'

const principles = [
  [Users, 'Access Permissions', 'Access to protected research information is subject to authentication and applicable permissions.'],
  [Layers, 'Source-Data Rights', 'Research information must be used in accordance with the permissions and usage rights of its original sources.'],
  [ShieldCheck, 'Responsible Information Use', 'Use research information for appropriate scientific investigation, respecting its documented context and conditions.'],
  [Waypoints, 'Evidence Traceability', 'Keep evidence, interpretations, and source context connected and distinguishable.'],
  [Lock, 'Research Confidentiality', 'Respect the sensitivity of restricted research information and avoid unauthorized disclosure.'],
  [FileText, 'Responsible Disclosure', 'Share research information only within applicable permissions, source-data rights, and disclosure requirements.'],
] as const

const scope = [
  ['rs-public', publicArt, FileText, 'Public Information', 'General platform information, publicly available research context, and approved informational materials intended to explain ResistMap and its research approach.'],
  ['rs-protected', protectedArt, Lock, 'Protected Research Resources', 'Research information that may be subject to applicable permissions, source restrictions, and responsible-use conditions.'],
] as const

const boundaries = [
  [Search, 'Research Exploration', 'Explore and examine research evidence within its documented context.'],
  [Layers, 'Scientific Context', 'Consider evidence together with its methods, provenance, and limitations.'],
  [Users, 'Human Judgment', 'Research interpretation remains a human responsibility requiring appropriate scientific expertise.'],
  [CircleSlash, 'No Clinical Recommendations', 'ResistMap does not provide clinical guidance, treatment recommendations, or patient-specific advice.'],
] as const

// left column first, then right column (matches the design)
const faqs = [
  [
    ['How is access to research information defined?', 'Access to protected research information depends on authentication, applicable permissions, and source-data usage rights. Access conditions may differ according to the research resource and its associated restrictions.'],
    ['Can research information be shared outside ResistMap?', 'Sharing research information must respect applicable source permissions and disclosure requirements. Permission to access information does not automatically establish permission to distribute it externally.'],
    ['Does ResistMap provide clinical recommendations?', 'No. ResistMap is intended for research and scientific evidence exploration. It does not provide clinical diagnosis, antibiotic recommendations, patient-specific advice, or treatment decisions.'],
  ],
  [
    ['How is conflicting or uncertain evidence handled?', 'Conflicting, missing, incomplete, and ambiguous evidence should remain distinguishable for further investigation and appropriate scientific review rather than being treated as established certainty.'],
    ['Is there a formal legal privacy policy?', 'This page is a general informational overview of responsible research access and information-use principles. Any applicable legal privacy documentation must be separately established, reviewed, and approved before publication.'],
    ['Is ResistMap certified by any specific security standard?', 'This overview does not establish or claim certification under a specific security standard, regulatory framework, or independent security accreditation. Any future certification claims must be supported by appropriate verification and approval.'],
  ],
]

export default function PrivacyPage() {
  return <div className="pf pv">
    <section id="privacy-hero" className="pf-hero">
      <img className="pf-hero-art" src={shield} alt="" width={1557} height={813} fetchPriority="high" />
      <div className="pf-hero-copy">
        <p className="pf-pill"><ShieldCheck aria-hidden size={20} />PRIVACY &amp; SECURITY</p>
        <h1><span>Responsible access.</span><span>Transparent research.</span></h1>
        <p className="pf-lead">A research-focused approach to information access, respecting source-data rights and supporting responsible, transparent research.</p>
        <div className="pf-actions">
          <a className="btn solid pf-btn" href="#our-approach">Explore Our Principles<ArrowRight aria-hidden size={22} /></a>
          <a className="btn pf-btn pf-ghost" href="#research-boundaries"><Layers aria-hidden size={22} />Research Boundaries</a>
        </div>
      </div>
    </section>

    <section id="our-approach" className="pf-wrap pv-sec">
      <SectionIntro eyebrow="OUR APPROACH" title="Responsible handling of research information.">Key principles that guide how research information is accessed, used, and shared within ResistMap.</SectionIntro>
      <div className="pv-approach">
        <img className="pv-key" src={keyArt} alt="" width={1170} height={690} loading="lazy" />
        <ul>{principles.map(([Icon, t, d]) => <li key={t} className="pv-card"><span className="pf-tile" aria-hidden><Icon size={28} strokeWidth={1.6} /></span><div><h3>{t}</h3><p>{d}</p></div></li>)}</ul>
      </div>
    </section>

    <section id="information-scope" className="pf-wrap pv-sec">
      <SectionIntro eyebrow="INFORMATION SCOPE" title="Clear boundaries for research information.">ResistMap distinguishes between information that can be openly explored and research resources that require appropriate permissions.</SectionIntro>
      <div className="pv-scope">{scope.map(([c, art, Icon, t, d]) => <article key={t} className={c}>
        <img src={art} alt="" loading="lazy" />
        <div><Icon aria-hidden size={38} strokeWidth={1.5} /><h3>{t}</h3><p>{d}</p></div>
      </article>)}</div>
    </section>

    <section id="research-boundaries" className="pf-wrap pv-sec">
      <div className="pv-bounds">
        <img className="l" src={dna} alt="" loading="lazy" /><img className="r" src={bacterium} alt="" loading="lazy" />
        <header><p className="pf-eyebrow">OUR RESEARCH BOUNDARIES</p><h2>Research use only.</h2><p>ResistMap is designed to support scientific exploration and research investigation, not clinical use.</p></header>
        {boundaries.map(([Icon, t, d]) => <article key={t}><Icon aria-hidden size={36} strokeWidth={1.5} /><h3>{t}</h3><p>{d}</p></article>)}
      </div>
    </section>

    <section id="privacy-faq" className="pf-wrap pv-sec">
      <SectionIntro eyebrow="FREQUENT QUESTIONS" title="Questions about privacy and research use.">Answers to common questions about access, use, and the role of ResistMap in research.</SectionIntro>
      <div className="pv-faqs">{faqs.map((col, i) => <div key={i}>{col.map(([q, a]) => <FAQAccordionItem key={q} q={q} a={a} />)}</div>)}</div>
    </section>

    <section id="transparency-notice" className="pf-wrap pv-sec"><div className="pf-notice"><ShieldCheck aria-hidden size={56} strokeWidth={1.4} /><i aria-hidden /><div><h2>Transparency without unsupported assurances.</h2><p>This overview describes our approach to responsible access and research use. It is not a legal privacy policy, security guarantee, or statement of regulatory compliance.</p></div></div></section>

    <section className="pf-wrap"><div className="pf-cta">
      <img className="l" src={ctaDna} alt="" loading="lazy" /><img className="r" src={ctaBacterium} alt="" loading="lazy" />
      <h2>Research responsibly. Explore with confidence.</h2>
      <p>Discover how ResistMap supports transparent and responsible AMR research.</p>
      <div className="pf-cta-actions"><Link className="pf-cta-primary" to="/platform"><Layers aria-hidden size={22} />Explore the Platform</Link><Link className="pf-cta-ghost" to="/research"><FlaskConical aria-hidden size={22} />Learn About Our Research<ArrowRight aria-hidden size={22} /></Link></div>
    </div></section>
  </div>
}
