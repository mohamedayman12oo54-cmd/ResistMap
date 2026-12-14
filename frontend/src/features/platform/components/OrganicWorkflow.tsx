import { ClipboardCheck, FileText, Fingerprint, Folder, Network, Search } from 'lucide-react'
import type { ReactNode } from 'react'
import SectionIntro from './SectionIntro'
import useReveal from './useReveal'
import { workflow } from '../data/content'
const icons: Record<string, ReactNode> = {
  explore: <Search size={34} strokeWidth={1.6} />, investigate: <Fingerprint size={34} strokeWidth={1.6} />, organize: <Folder size={34} strokeWidth={1.6} />, review: <ClipboardCheck size={34} strokeWidth={1.6} />, report: <FileText size={34} strokeWidth={1.6} />,
}
export default function OrganicWorkflow() {
  const [ref, shown] = useReveal<HTMLOListElement>()
  return <section id="research-workflow" className="pf-wrap pf-flow-sec" aria-labelledby="pf-flow-h">
    <svg className="pf-flow-waves" viewBox="0 0 1440 400" preserveAspectRatio="none" aria-hidden><path d="M0 220C240 130 420 300 720 210S1180 120 1440 230V400H0Z" /><path d="M0 270C260 200 460 340 760 270S1200 190 1440 280" fill="none" /></svg>
    <SectionIntro id="pf-flow-h" eyebrow="RESEARCH WORKFLOW" icon={<Network aria-hidden size={22} strokeWidth={1.7} />} title="From evidence to research understanding.">A transparent research journey that keeps evidence, context, and interpretation connected.</SectionIntro>
    <ol ref={ref} className={shown ? 'pf-flow in' : 'pf-flow'}>
      <svg className="pf-line pf-line-h" viewBox="0 0 1000 88" preserveAspectRatio="none" aria-hidden><path pathLength={1} vectorEffect="non-scaling-stroke" d="M100 44C160 14 240 74 300 44S440 14 500 44S640 74 700 44S840 14 900 44" /><circle className="pf-runner" r="5"><animateMotion dur="7s" repeatCount="indefinite" path="M100 44C160 14 240 74 300 44S440 14 500 44S640 74 700 44S840 14 900 44" /></circle></svg>
      <svg className="pf-line pf-line-v" viewBox="0 0 24 500" preserveAspectRatio="none" aria-hidden><path pathLength={1} vectorEffect="non-scaling-stroke" d="M12 20C0 70 24 110 12 150S0 230 12 270S24 350 12 390S0 450 12 480" /></svg>
      {[20, 40, 60, 80].map((l) => <i key={l} aria-hidden className="pf-bead" style={{ left: `${l}%` }} />)}
      {workflow.map((s, i) => <li key={s.key} style={{ ['--i' as string]: i }}><span className="pf-node" aria-hidden>{icons[s.key]}</span><div><h3>{s.title}</h3><p>{s.text}</p></div></li>)}
    </ol>
  </section>
}
