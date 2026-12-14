import { ArrowRight, User } from 'lucide-react'
import { Link } from 'react-router'
export default function HeroActions() {
  return <div className="actions"><a className="btn solid" href="#capabilities">Explore the Platform<ArrowRight size={19} /></a><Link className="btn line" to="/login"><User size={19} />Sign In</Link></div>
}
