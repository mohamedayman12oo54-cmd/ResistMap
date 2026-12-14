import { ArrowRight, User } from 'lucide-react'
import { Link } from 'react-router'
import dna from '../../../assets/platform/cta-dna.webp'
import bacterium from '../../../assets/platform/cta-bacterium.webp'
export default function PlatformCTA() {
  return <section className="pf-wrap" aria-labelledby="pf-cta-h"><div className="pf-cta">
    <img className="l" src={dna} alt="" width={585} height={264} loading="lazy" decoding="async" />
    <img className="r" src={bacterium} alt="" width={519} height={264} loading="lazy" decoding="async" />
    <h2 id="pf-cta-h">Explore a more structured research experience.</h2>
    <p>Discover how evidence, research context, and scientific review come together within ResistMap.</p>
    <div className="pf-cta-actions"><Link className="pf-cta-primary" to="/login"><User aria-hidden size={22} />Sign In</Link><Link className="pf-cta-ghost" to="/#about">Learn About Our Research<ArrowRight aria-hidden size={22} /></Link></div>
  </div></section>
}
