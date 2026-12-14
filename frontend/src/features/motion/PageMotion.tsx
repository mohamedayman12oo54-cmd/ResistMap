import { useLayoutEffect } from 'react'
import { useLocation } from 'react-router'
import './motion.css'

const reduced = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches

type From = 'up' | 'left' | 'right' | 'zoom' | 'down' | 'art'
const frames: Record<From, Keyframe> = {
  up: { opacity: 0, translate: '0 40px' },
  down: { opacity: 0, translate: '0 -30px' },
  left: { opacity: 0, translate: '-60px 0' },
  right: { opacity: 0, translate: '60px 0' },
  zoom: { opacity: 0, scale: '0.92' },
  art: { opacity: 0, scale: '1.08' },
}

// [selector, direction, delay between siblings in ms]
const everywhere: [string, From, number][] = [['.cols > *', 'up', 100], ['.notice, .legal', 'up', 80]]
// The platform page has its own reveals, so these apply to the home page only.
const home: [string, From, number][] = [
  ['.m-art', 'art', 0], ['.site-nav', 'down', 0], ['.m-eyebrow, .m-copy h1 span, .m-lead span, .m-note, .m-copy > a', 'left', 110],
  ['.m-cards article', 'up', 140], ['.m-strip', 'up', 0],
  ['.about > *', 'up', 120], ['.heading > *', 'up', 100],
  ['.cap', 'up', 130], ['.step', 'left', 120], ['.principles > *', 'up', 120], ['.person', 'zoom', 110],
  ['.panel', 'left', 0], ['.panel li', 'left', 90], ['.faqs', 'right', 0], ['.faq', 'up', 70],
  ['.cta', 'zoom', 0],
]

// opacity only moves a few pixels here, so the layout stays as designed
const research: [string, From, number][] = [
  ['.pf-hero-copy > *', 'left', 90], ['.pf-connected-copy > *', 'up', 80], ['.rs-amr-art', 'right', 0], ['.rs .pf-intro', 'up', 0],
  ['.rs-focus > *, .rs-stages > *, .rs-people > *', 'up', 120], ['.rs-principles > *', 'up', 90], ['.pf-notice, .pf-cta', 'zoom', 0],
]

const privacy: [string, From, number][] = [
  ['.pf-hero-copy > *', 'left', 90], ['.pv .pf-intro', 'up', 0], ['.pv-key', 'left', 0], ['.pv-approach li, .pv-faqs > *', 'up', 90],
  ['.pv-scope > *', 'up', 140], ['.pv-bounds > header, .pv-bounds > article', 'up', 90], ['.pf-notice, .pf-cta', 'zoom', 0],
]

export default function PageMotion() {
  const { pathname } = useLocation()

  // layout effect: hide targets before the first paint so nothing flashes
  useLayoutEffect(() => {
    if (reduced()) return
    const pending = new Map<Element, Animation>()
    const io = new IntersectionObserver((entries) => entries.forEach((e) => {
      if (!e.isIntersecting) return
      pending.get(e.target)?.play()
      io.unobserve(e.target)
    }), { threshold: 0.12 })
    const list = pathname === '/' ? [...home, ...everywhere] : pathname === '/research' ? research : pathname === '/privacy-security' ? privacy : everywhere
    list.forEach(([selector, from, gap]) => {
      document.querySelectorAll(selector).forEach((el, i) => {
        // "backwards" keeps the start state while paused and releases the element afterwards,
        // so the existing hover effects keep working
        const anim = el.animate([frames[from], { opacity: 1, translate: '0 0', scale: '1' }], {
          duration: from === 'art' ? 1800 : 900, delay: i * gap,
          easing: 'cubic-bezier(.2,.7,.2,1)', fill: 'backwards',
        })
        anim.pause()
        pending.set(el, anim)
        io.observe(el)
      })
    })
    return () => { io.disconnect(); pending.forEach((a) => a.cancel()) }
  }, [pathname])

  return <div className="fx-progress" aria-hidden />
}
