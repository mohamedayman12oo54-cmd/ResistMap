import { Users } from 'lucide-react'
import { audiences } from '../data/content'
import AudienceCard from './AudienceCard'
import SectionHeading from './SectionHeading'
export default function AudienceSection() {
  return <section className="wrap"><SectionHeading icon={Users} eyebrow="WHO IS IT FOR?" title="Designed for the AMR research community." text="Supporting different perspectives across antimicrobial resistance research and evidence investigation." /><div className="grid four">{audiences.map(([i, t, d]) => <AudienceCard key={t} image={i} title={t} text={d} />)}</div></section>
}
