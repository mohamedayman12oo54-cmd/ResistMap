import { ShieldCheck } from 'lucide-react'
export default function ResearchOnlyNotice() {
  return <section id="research-boundaries" className="pf-wrap" aria-labelledby="pf-note-h"><div className="pf-notice"><ShieldCheck aria-hidden size={56} strokeWidth={1.4} /><i aria-hidden /><div><h2 id="pf-note-h">Designed for research, not clinical decisions.</h2><p>ResistMap supports scientific evidence exploration and research investigation. It does not replace laboratory testing, qualified scientific expertise, or clinical judgment.</p></div></div></section>
}
