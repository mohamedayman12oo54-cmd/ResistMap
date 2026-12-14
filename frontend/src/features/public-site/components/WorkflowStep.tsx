import type { LucideIcon } from 'lucide-react'
export default function WorkflowStep({ n, icon: Icon, title, text }: { n: number; icon: LucideIcon; title: string; text: string }) {
  return <li className="card step"><span className="tile"><Icon size={28} strokeWidth={1.7} /></span><div><h3><b>0{n}</b>{title}</h3><p>{text}</p></div></li>
}
