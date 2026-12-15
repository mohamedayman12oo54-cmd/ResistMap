
import {coreMode} from '../features/auth/api/authApi'
import { SessionGate } from '../features/auth/SessionGate';
import { Navigate, Route, Routes } from 'react-router-dom';

// Public marketing site
import PublicLayout from '../layouts/PublicLayout';
import HomePage from '../features/public-site/pages/HomePage';
import PlatformPage from '../features/platform/pages/PlatformPage';
import ResearchPage from '../features/research/ResearchPage';
import PrivacyPage from '../features/privacy/PrivacyPage';

// Auth + account-request flow
import SignInPage from '../features/auth/pages/SignInPage';
import NoticePage from '../features/auth/pages/NoticePage';
import { AccountHelpPage, ForgotPasswordPage } from '../features/auth/pages/ForgotPasswordPage';
import SetPasswordPage from '../features/onboarding/SetPasswordPage'
import {RequestFlow} from '../features/onboarding/RequestFlow'
import RequestAccessPage from '../features/onboarding/RequestAccessPage';
import { StatusPage } from "../features/auth/Review"
import { OnboardingPage } from '../features/onboarding/pages/OnboardingPage'
import { Workspace } from '../features/workspace/Workspace'
import { titles } from '../features/workspace/model'
export function App() {
  return (
    <Routes>
      <Route path="/fuel" element={<Navigate replace to="/ai-lab/models"/>}/>
      {/* Public marketing site */}
      <Route element={<PublicLayout />}>
        <Route path="/" element={<HomePage />} />
        <Route path="/platform" element={<PlatformPage />} />
        <Route path="/research" element={<ResearchPage />} />
        <Route path="/privacy-security" element={<PrivacyPage />} />
      </Route>

      {/* Authentication + request-access flow */}
      <Route path="/login" element={<SignInPage />} />
      <Route path="/sign-in" element={<Navigate to="/login" replace />} />
      <Route path="/account-help" element={<AccountHelpPage />} />
      <Route path="/forgot-password" element={<ForgotPasswordPage />} />
      {!coreMode&&<Route element={<RequestFlow/>}>
        <Route path="/request-access" element={<RequestAccessPage />} />
        <Route path="/set-password" element={<SetPasswordPage />} />
      </Route>}
      {coreMode&&<Route path="/request-access" element={<AccountHelpPage/>}/>}
      <Route path="/request-access/submitted" element={<StatusPage />} />
      <Route path="/request-access/pending" element={<StatusPage />} />
      <Route path="/request-access/approved" element={<StatusPage />} />

      <Route path="/verify-email" element={<StatusPage />} />

      {/* Onboarding tour */}
      <Route path="/onboarding" element={<Navigate to="/onboarding/1" replace />} />
      <Route path="/onboarding/:stepIndex" element={<OnboardingPage />} />

      <Route path="/reset-password" element={<ForgotPasswordPage />} />
      <Route element={<SessionGate />}>
        {Object.keys(titles).map(path => <Route key={path} path={path} element={<Workspace />} />)}
      </Route>
      {/* Real 404 for everything else */}
      <Route path="*" element={<NoticePage kind="notFound" />} />
    </Routes>
  );
}
