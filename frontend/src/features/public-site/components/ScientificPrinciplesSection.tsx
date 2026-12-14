import { ShieldCheck } from 'lucide-react'
import { principles } from '../data/content'
import PrincipleItem from './PrincipleItem'
export default function ScientificPrinciplesSection() {
  return <section id="principles" className="wrap principles"><div><p className="eyebrow"><ShieldCheck size={18} />SCIENTIFIC PRINCIPLES</p><h2>Built around scientific responsibility.</h2></div>{principles.map(([i, t, d]) => <PrincipleItem key={t} icon={i} title={t} text={d} />)}</section>
}
