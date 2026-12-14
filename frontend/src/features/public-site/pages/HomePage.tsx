import MainScreen from '../components/MainScreen'
import AboutSection from '../components/AboutSection'
import CapabilitiesSection from '../components/CapabilitiesSection'
import ResearchWorkflow from '../components/ResearchWorkflow'
import ScientificPrinciplesSection from '../components/ScientificPrinciplesSection'
import AudienceSection from '../components/AudienceSection'
import ResponsibleResearchPanel from '../components/ResponsibleResearchPanel'
import FAQSection from '../components/FAQSection'
import FinalCTASection from '../components/FinalCTASection'
import '../styles/main-screen.css'
import '../styles/home.css'
export default function HomePage() {
  return <><MainScreen /><AboutSection /><CapabilitiesSection /><ResearchWorkflow /><ScientificPrinciplesSection /><AudienceSection /><div className="wrap duo"><ResponsibleResearchPanel /><FAQSection /></div><FinalCTASection /></>
}
