import { useEffect } from 'react'
import { Link, useParams } from 'react-router-dom'
import { ArrowLeft, ArrowRight, Check, Home, Info, Layers, Rocket, Search, Share2, SkipForward } from 'lucide-react'
import BrandLogo from '../../public-site/components/BrandLogo'
import {ONBOARDING_STEPS as steps} from '../data/steps'
import welcome from '../../../assets/onboarding/welcome.png'
import cases from '../../../assets/onboarding/cases.png'
import explore from '../../../assets/onboarding/explore.png'
import finale from '../../../assets/onboarding/finale.png'
import investigate from '../../../assets/onboarding/investigate.png'

const art=[welcome,explore,investigate,cases,finale]
const icons=[Home,Search,Share2,Layers,Rocket]
export function OnboardingPage(){
  const n=Number(useParams().stepIndex)
  const dashboard='/dashboard'
  const step=steps[n-1]??steps[0]
  const index=step.index
  const to=(num:number)=>'/onboarding/'+num
  useEffect(()=>{document.title=step.navLabel+' | ResistMap'},[step])
  return <div className="rtour">
    <header><Link to="/"><BrandLogo/></Link><span>Antimicrobial Resistance Research Platform</span><Link className="minor" to={dashboard}>Skip Tour <SkipForward/></Link></header>
    <nav className="steps" aria-label="Tour steps">{steps.map((s,i)=>{
      const Icon=i+1<index?Check:icons[i]
      return <Link data-done={i+1<index} key={s.id} to={to(s.index)} aria-current={s.index===index?'step':undefined}><i><Icon/></i>{s.navLabel}</Link>
    })}</nav>
    <main className="sheet slide">
      <div><span className="step-number">{step.badge}</span>
      <h1>{step.headingTop}<br/><em>{step.headingBottom}</em></h1>
      <p>{step.description}</p><aside><Info/>{step.note}</aside></div>
      <img src={art[index-1]} alt=""/>
      <div className="controls">
        {index===1?<button disabled className="minor"><ArrowLeft/> Back</button>:<Link className="minor" to={to(index-1)}><ArrowLeft/> Back</Link>}
        <div className="dots">{steps.map(s=><Link key={s.id} aria-label={'Go to step '+s.index} aria-current={index===s.index?'step':undefined} to={to(s.index)}/>)}</div>
        <Link className="primary" to={index===steps.length?dashboard:to(index+1)}>{step.continueLabel}<ArrowRight/></Link>
      </div>
    </main>
  </div>
}
