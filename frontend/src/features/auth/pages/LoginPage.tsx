import { Link } from 'react-router'
import BrandLogo from '../../public-site/components/BrandLogo'
export default function LoginPage({ notFound = false, requestAccess = false }) {
  const title = notFound ? 'Page not found' : requestAccess ? 'Request Access is not available yet' : 'Sign In is not available yet'
  const text = notFound ? 'This address has no page.' : requestAccess ? 'Access requests have not been connected to this build.' : 'Authentication has not been connected to this build.'
  return <main className="login"><BrandLogo /><h1>{title}</h1><p>{text}</p><Link className="btn solid" to="/">Back to Home</Link></main>
}
