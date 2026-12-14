import { useEffect, useRef } from 'react'
import PlatformHero from '../components/PlatformHero'
import ConnectedResearchIntro from '../components/ConnectedResearchIntro'
import CoreCapabilities from '../components/CoreCapabilities'
import OrganicWorkflow from '../components/OrganicWorkflow'
import ConnectedEvidence from '../components/ConnectedEvidence'
import ResearchOnlyNotice from '../components/ResearchOnlyNotice'
import PlatformCTA from '../components/PlatformCTA'
import '../styles/platform.css'

// [selector, variant, stagger siblings]. 'none' only toggles the .in class (CSS does the rest).
const reveals: [string, string, boolean][] = [
  ['.pf-connected-copy > *', 'up', true], ['.pf-layers', 'zoom', false],
  ['.pf-caps .pf-intro', 'up', false], ['.pf-explorer', 'left', false], ['.pf-side > *', 'right', true],
  ['.pf-strip', 'up', false], ['.pf-strip article', 'up', true],
  ['.pf-flow-sec .pf-intro', 'up', false],
  ['.pf-evidence', 'zoom', false], ['.pf-ev-copy > *', 'up', true], ['.pf-ev-art', 'none', false],
  ['.pf-notice', 'up', false], ['.pf-cta', 'zoom', false], ['.pf-cta-actions', 'up', false],
]

export default function PlatformPage() {
  const root = useRef<HTMLDivElement>(null)
  useEffect(() => {
    const el = root.current
    if (!el || window.matchMedia('(prefers-reduced-motion: reduce)').matches) return
    el.classList.add('pf-anim')
    const targets: HTMLElement[] = []
    reveals.forEach(([sel, variant, stagger]) => {
      el.querySelectorAll<HTMLElement>(sel).forEach((n, i) => {
        n.dataset.rv = variant
        n.style.setProperty('--d', String(stagger ? i : 0))
        targets.push(n)
      })
    })
    const timers: number[] = []
    const io = new IntersectionObserver((entries) => entries.forEach((e) => {
      if (!e.isIntersecting) return
      const n = e.target as HTMLElement
      n.classList.add('in'); io.unobserve(n)
      // hand hover/transform control back to the component once the reveal has finished
      timers.push(window.setTimeout(() => { if (n.dataset.rv !== 'none') delete n.dataset.rv }, 2400))
    }), { threshold: 0.18, rootMargin: '0px 0px -6% 0px' })
    targets.forEach((n) => io.observe(n))
    return () => { io.disconnect(); timers.forEach(clearTimeout); el.classList.remove('pf-anim') }
  }, [])
  return <div className="pf" ref={root}><PlatformHero /><ConnectedResearchIntro /><CoreCapabilities /><OrganicWorkflow /><ConnectedEvidence /><ResearchOnlyNotice /><PlatformCTA /></div>
}
