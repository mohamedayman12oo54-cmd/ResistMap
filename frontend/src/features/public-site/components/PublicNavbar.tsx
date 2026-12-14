import { useEffect, useState } from 'react'
import { ArrowRight, FlaskConical, House, Layers, Menu, Shield, User, X } from 'lucide-react'
import { Link, useLocation } from 'react-router'
import BrandLogo from './BrandLogo'
import '../styles/navbar.css'

const links = [
  { to: '/', label: 'Home', Icon: House },
  { to: '/platform', label: 'Platform', Icon: Layers },
  { to: '/research', label: 'Research', Icon: FlaskConical },
  { to: '/privacy-security', label: 'Privacy & Security', Icon: Shield },
]

export default function PublicNavbar() {
  return <Navigation key={useLocation().pathname} />
}

function Navigation() {
  const { pathname } = useLocation()
  const [open, setOpen] = useState(false)
  const [scrolled, setScrolled] = useState(false)

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 10)
    onScroll()
    window.addEventListener('scroll', onScroll, { passive: true })
    return () => window.removeEventListener('scroll', onScroll)
  }, [])
  const toTop = () => { setOpen(false); if (pathname === '/') window.scrollTo({ top: 0, behavior: 'smooth' }) }
  return (
    <header className={`site-nav${scrolled ? ' scrolled' : ''}${open ? ' open' : ''}`}>
      <Link className="site-nav__logo" to="/" onClick={toTop} aria-label="ResistMap home"><BrandLogo /></Link>
      <i className="site-nav__sep" aria-hidden />
      <nav className="site-nav__links" id="site-menu" aria-label="Main">
        {links.map(({ to, label, Icon }) => (
          <Link key={to} to={to} aria-current={pathname === to ? 'page' : undefined} onClick={to === '/' ? toTop : () => setOpen(false)}>
            <Icon aria-hidden /><span>{label}</span>
          </Link>
        ))}
        <div className="site-nav__actions site-nav__actions--menu">
          <Link className="site-nav__btn site-nav__btn--line" to="/login"><User aria-hidden />Sign In</Link>
          <Link className="site-nav__btn site-nav__btn--solid" to="/request-access">Request Access<ArrowRight aria-hidden /></Link>
        </div>
      </nav>
      <i className="site-nav__sep site-nav__sep--right" aria-hidden />
      <div className="site-nav__actions">
        <Link className="site-nav__btn site-nav__btn--line" to="/login"><User aria-hidden />Sign In</Link>
        <Link className="site-nav__btn site-nav__btn--solid" to="/request-access">Request Access<ArrowRight aria-hidden /></Link>
      </div>
      <button className="site-nav__burger" type="button" aria-label="Menu" aria-expanded={open} aria-controls="site-menu" onClick={() => setOpen(!open)}>{open ? <X /> : <Menu />}</button>
    </header>
  )
}

