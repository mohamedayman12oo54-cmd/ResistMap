import panels from '../../../assets/platform/connected-evidence-panels.webp'
import { principlePanels } from '../data/content'
export default function ConnectedEvidence() {
  return <section id="connected-evidence" className="pf-wrap" aria-labelledby="pf-ev-h">
    <div className="pf-evidence">
      <div className="pf-ev-copy"><i aria-hidden /><h2 id="pf-ev-h">Connected evidence. Clearer research context.</h2><p>ResistMap's research approach keeps original evidence, research context, scientific interpretation, and review distinguishable.</p></div>
      <figure className="pf-ev-art">
        <img src={panels} alt="" width={1500} height={492} loading="lazy" decoding="async" />
        <ul>{principlePanels.map((p) => <li key={p.label} style={{ left: `${p.left}%`, top: `${p.top}%` }}>{p.label}</li>)}</ul>
      </figure>
    </div>
  </section>
}
