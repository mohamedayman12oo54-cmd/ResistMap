import { useEffect } from 'react'
import { Outlet, useLocation } from 'react-router'
import PublicNavbar from '../features/public-site/components/PublicNavbar'
import PublicFooter from '../features/public-site/components/PublicFooter'
import PageMotion from '../features/motion/PageMotion'
function ScrollManager() {
  const { pathname, hash } = useLocation()
  useEffect(() => {
    if (hash) { document.getElementById(hash.slice(1))?.scrollIntoView(); return }
    window.scrollTo(0, 0)
  }, [pathname, hash])
  return null
}
export default function PublicLayout() {
  return <div><ScrollManager /><PageMotion /><PublicNavbar /><main><Outlet /></main><PublicFooter /></div>
}
