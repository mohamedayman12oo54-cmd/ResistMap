import type { LucideIcon } from 'lucide-react'
export default function CapabilityCard({ icon: Icon, title, text }: { icon: LucideIcon; title: string; text: string }) {
  return <article className="card cap"><span className="tile"><Icon size={34} strokeWidth={1.6} /></span><div><h3>{title}</h3><p>{text}</p></div></article>
}
