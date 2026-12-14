import type { LucideIcon } from 'lucide-react'
export default function SectionHeading({ icon: Icon, eyebrow, title, text }: { icon: LucideIcon; eyebrow: string; title: string; text: string }) {
  return <div className="heading"><p className="eyebrow"><Icon size={17} />{eyebrow}</p><h2>{title}</h2><p>{text}</p></div>
}
