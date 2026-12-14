import layers from '../../../assets/platform/connected-research-layers.webp'
import { layerLabels } from '../data/content'
export default function ConnectedResearchIntro() {
  return <section id="connected-research" className="pf-wrap pf-connected" aria-labelledby="pf-connected-h">
    <div className="pf-connected-copy">
      <p className="pf-eyebrow pf-eyebrow-lg"><i aria-hidden />BUILT FOR EVIDENCE-FOCUSED RESEARCH</p>
      <h2 id="pf-connected-h" className="pf-h2-lg">Research tools with a connected purpose.</h2>
      <p>Antimicrobial resistance research requires examining laboratory observations, reported identifiers, and genomic records within their original scientific context.</p>
      <p>ResistMap brings these elements together in a structured research environment while preserving source information, scientific uncertainty, and human interpretation.</p>
    </div>
    <figure className="pf-layers">
      <img src={layers} alt="Three floating glass layers: source records, laboratory observations and research context." width={1140} height={615} loading="lazy" decoding="async" />
      <ul>{layerLabels.map((l) => <li key={l.text} style={{ top: `${l.top}%` }}><span aria-hidden className="ln" /><span aria-hidden className="dot" /><b>{l.text}</b></li>)}</ul>
    </figure>
  </section>
}
