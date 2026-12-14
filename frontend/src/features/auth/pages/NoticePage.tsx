import { Link } from 'react-router'
import BrandLogo from '../../public-site/components/BrandLogo'

const copy = {
  notFound: ['Page not found', 'This address has no page.'],
  requestAccess: ['Request Access is not available yet', 'Access requests have not been connected to this build.'],
  forgotPassword: ['Password recovery is not available yet', 'Password recovery has not been connected to this build.'],
} as const

export default function NoticePage({ kind = 'notFound' }: { kind?: keyof typeof copy }) {
  const [title, text] = copy[kind]
  return <main className="login"><BrandLogo /><h1>{title}</h1><p>{text}</p><Link className="btn solid" to="/">Back to Home</Link></main>
}
