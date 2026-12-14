import { Waypoints } from 'lucide-react'
import { steps } from '../data/content'
import SectionHeading from './SectionHeading'
import WorkflowStep from './WorkflowStep'
export default function ResearchWorkflow() {
  return <section id="workflow" className="wrap"><SectionHeading icon={Waypoints} eyebrow="RESEARCH WORKFLOW" title="From evidence to research understanding." text="A transparent research workflow that keeps evidence, context, and interpretation connected." /><ol className="flow">{steps.map(([i, t, d], x) => <WorkflowStep key={t} n={x + 1} icon={i} title={t} text={d} />)}</ol></section>
}
