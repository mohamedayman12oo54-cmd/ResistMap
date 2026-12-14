import { useId, useState } from 'react'
import { ChevronDown } from 'lucide-react'
export default function FAQAccordionItem({ q, a }: { q: string; a: string }) {
  const [open, setOpen] = useState(false)
  const id = useId()
  return <div className={open ? 'faq open' : 'faq'}><button aria-expanded={open} aria-controls={id} onClick={() => setOpen(!open)}>{q}<ChevronDown aria-hidden size={20} /></button><div className="answer" id={id}><p>{a}</p></div></div>
}
