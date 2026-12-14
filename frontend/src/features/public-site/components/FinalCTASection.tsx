import left from '../../../assets/scientific/cta-left.webp'
import right from '../../../assets/scientific/cta-right.webp'
import HeroActions from './HeroActions'
export default function FinalCTASection() {
  return <section className="wrap cta"><img className="l" src={left} alt="" loading="lazy" /><img className="r" src={right} alt="" loading="lazy" /><p className="brand">RESISTMAP</p><h2>A clearer path to AMR research.</h2><p>Explore the platform's research approach and discover a more structured way to investigate evidence.</p><HeroActions /></section>
}
