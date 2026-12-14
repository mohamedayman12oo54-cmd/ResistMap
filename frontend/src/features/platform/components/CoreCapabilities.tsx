import { ClipboardCheck, Database, FileText, FlaskConical, Fingerprint, Folder } from 'lucide-react'
import type { ReactNode } from 'react'
import explorer from '../../../assets/platform/evidence-explorer-visual.webp'
import SectionIntro from './SectionIntro'
const Tile = ({ children }: { children: ReactNode }) => <span className="pf-tile" aria-hidden>{children}</span>
export default function CoreCapabilities() {
  return <section id="capabilities" className="pf-wrap pf-caps" aria-labelledby="pf-caps-h">
    <SectionIntro id="pf-caps-h" eyebrow="CORE CAPABILITIES" title="Everything starts with evidence.">A collection of research-focused capabilities to explore, investigate, organize, and review AMR evidence.</SectionIntro>
    <div className="pf-bento">
      <article className="pf-explorer">
        <div className="pf-explorer-copy"><Database aria-hidden className="pf-db" strokeWidth={1.4} /><h3>Evidence Explorer</h3><p>Explore source-reported laboratory observations, research records, and their original context.</p></div>
        <img src={explorer} alt="" width={714} height={288} loading="lazy" decoding="async" />
      </article>
      <div className="pf-side">
        <article className="pf-glass pf-sec"><Tile><Fingerprint size={40} strokeWidth={1.5} /></Tile><div><h3>Identity Investigation</h3><p>Examine reported identifiers and potential relationships while preserving ambiguity.</p></div></article>
        <article className="pf-glass pf-sec"><Tile><Folder size={40} strokeWidth={1.5} /></Tile><div><h3>Research Cases</h3><p>Organize relevant evidence around defined research questions.</p></div></article>
      </div>
      <div className="pf-glass pf-strip">
        <article><Tile><FlaskConical size={40} strokeWidth={1.5} /></Tile><div><h3>AST Evidence</h3><p>Inspect antimicrobial susceptibility testing observations with their reported measurements, methods, and context.</p></div></article>
        <article><Tile><ClipboardCheck size={40} strokeWidth={1.5} /></Tile><div><h3>Research Review</h3><p>Document interpretations, disagreements, missing information, and unresolved research findings.</p></div></article>
        <article><Tile><FileText size={40} strokeWidth={1.5} /></Tile><div><h3>Research Reporting</h3><p>Structure research findings with traceable references, documented interpretations, and clearly stated limitations.</p></div></article>
      </div>
    </div>
  </section>
}
