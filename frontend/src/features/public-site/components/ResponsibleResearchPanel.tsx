import { CircleCheck, ShieldCheck } from 'lucide-react'
export default function ResponsibleResearchPanel() {
  return <section id="responsibility" className="panel"><ShieldCheck className="big" size={40} strokeWidth={1.6} /><div><h2>Research with responsibility.</h2><p>ResistMap is intended for research and scientific evidence exploration. It does not replace laboratory testing, qualified scientific expertise, or clinical judgment.</p></div><ul>{['Research-oriented use', 'Respect for source-data permissions', 'Preservation of scientific uncertainty', 'No clinical diagnosis or treatment recommendations.'].map(t => <li key={t}><CircleCheck size={18} />{t}</li>)}</ul></section>
}
