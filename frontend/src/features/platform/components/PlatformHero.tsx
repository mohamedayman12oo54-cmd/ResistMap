import { ArrowRight, CirclePlay, Layers } from 'lucide-react'
import heroArt from '../../../assets/platform/platform-hero.webp'
export default function PlatformHero() {
  return <section id="platform-hero" className="pf-hero" aria-labelledby="pf-h1">
    <svg className="pf-hero-waves" viewBox="0 0 1440 640" preserveAspectRatio="none" aria-hidden><path d="M0 520C220 440 380 600 640 540S1060 420 1440 520V640H0Z" /><path d="M0 560C260 500 420 640 700 580S1100 480 1440 570" fill="none" /></svg>
    <img className="pf-hero-art" src={heroArt} alt="" width={1632} height={744} fetchPriority="high" decoding="async" />
    <div className="pf-hero-copy">
      <p className="pf-pill"><Layers aria-hidden size={20} />THE RESISTMAP PLATFORM</p>
      <h1 id="pf-h1"><span>A structured workspace</span><span>for AMR research.</span></h1>
      <p className="pf-lead">Explore, organize, investigate, and review antimicrobial resistance evidence in a research-focused environment.</p>
      <div className="pf-actions">
        <a className="btn solid pf-btn" href="#capabilities">Explore Capabilities<ArrowRight aria-hidden size={22} /></a>
        <a className="btn pf-btn pf-ghost" href="#research-workflow"><CirclePlay aria-hidden size={22} />How It Works</a>
      </div>
    </div>
  </section>
}
