import type { LucideIcon } from 'lucide-react'
export default function PrincipleItem({ icon: Icon, title, text }: { icon: LucideIcon; title: string; text: string }) {
  return <article><Icon size={30} strokeWidth={1.6} /><h3>{title}</h3><p>{text}</p></article>
}
