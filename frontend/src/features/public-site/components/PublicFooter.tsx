import BrandLogo from './BrandLogo'
import FooterLinkGroup from './FooterLinkGroup'
import FooterResearchNotice from './FooterResearchNotice'
import FooterLegalBar from './FooterLegalBar'
const platform = [['Home', '/'], ['Platform Overview', '/platform'], ['Core Capabilities', '/platform#capabilities'], ['Research Workflow', '/platform#research-workflow']]
const research = [['AMR Research', '/research#amr-research'], ['Research Focus Areas', '/research#research-focus'], ['Scientific Principles', '/research#scientific-principles'], ['Scientific Limitations', '/research#scientific-limitations']]
const information = [['Privacy & Security', '/privacy-security'], ['Responsible Use', '/privacy-security#research-boundaries'], ['FAQs', '/privacy-security#privacy-faq'], ['Account help', '/account-help'], ['Sign In', '/login']]
export default function PublicFooter() {
  return <footer className="footer"><div className="wrap"><div className="cols"><div className="about-brand"><span className="plate"><BrandLogo /></span><p>A research-oriented platform for exploring antimicrobial resistance evidence, preserving provenance, and supporting transparent scientific investigation.</p></div>
    <FooterLinkGroup title="Platform" links={platform} />
    <FooterLinkGroup title="Research" links={research} />
    <FooterLinkGroup title="Information" links={information} />
  </div><FooterResearchNotice /><FooterLegalBar /></div></footer>
}
