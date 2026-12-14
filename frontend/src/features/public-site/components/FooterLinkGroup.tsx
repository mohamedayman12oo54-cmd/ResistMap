import { Link } from 'react-router'
export default function FooterLinkGroup({ title, links }: { title: string; links: string[][] }) {
  return <nav aria-label={title}><h3>{title}</h3>{links.map(([label, to]) => to.startsWith('#') ? <a key={label} href={to}>{label}</a> : <Link key={label} to={to}>{label}</Link>)}</nav>
}
