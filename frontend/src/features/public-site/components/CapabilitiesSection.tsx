import { Layers } from 'lucide-react'
import { capabilities } from '../data/content'
import CapabilityCard from './CapabilityCard'
import SectionHeading from './SectionHeading'
export default function CapabilitiesSection() {
  return <section id="capabilities" className="wrap"><SectionHeading icon={Layers} eyebrow="CORE CAPABILITIES" title="Everything starts with evidence." text="Explore, organize, and review antimicrobial resistance evidence through a structured research workflow." /><div className="grid three">{capabilities.map(([i, t, d]) => <CapabilityCard key={t} icon={i} title={t} text={d} />)}</div></section>
}
