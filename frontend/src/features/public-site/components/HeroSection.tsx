import { FlaskConical } from 'lucide-react'
import HeroActions from './HeroActions'
import ResearchDisclaimer from './ResearchDisclaimer'
import ScientificIllustration from './ScientificIllustration'
export default function HeroSection() {
  return <section className="hero"><div className="copy"><p className="eyebrow"><FlaskConical size={17} />AMR RESEARCH PLATFORM</p><h1><span>Explore AMR evidence.</span><span>Understand the connections.</span><span>Research with clarity.</span></h1><p className="lead">ResistMap helps researchers explore antimicrobial resistance evidence, review laboratory observations, and trace information back to its sources.</p><HeroActions /><ResearchDisclaimer /></div><ScientificIllustration /></section>
}
