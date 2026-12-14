import { CircleHelp } from 'lucide-react'
import { faqs } from '../data/content'
import FAQAccordionItem from './FAQAccordionItem'
export default function FAQSection() {
  return <section id="faq" className="faqs"><h2><CircleHelp size={28} />Frequently asked questions.</h2>{faqs.map(([q, a]) => <FAQAccordionItem key={q} q={q} a={a} />)}</section>
}
