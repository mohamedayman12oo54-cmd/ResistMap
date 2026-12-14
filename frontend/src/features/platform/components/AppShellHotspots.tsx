import { useState } from 'react'
import { signOut, type Session } from '../../auth/api/authApi'
import { useNavigate, useOutletContext } from 'react-router-dom';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { ACCOUNT_MENU_RECT, SIDEBAR_RECTS } from '../data/layoutRects';

/**
 * The sidebar (Dashboard / Evidence Explorer / Genome Explorer / Identity
 * Investigation / Research Cases / Research Analytics / Sign Out) is rendered
 * identically — pixel for pixel — on every screenshot, so this overlay is the
 * same on every page; only the destinations it can reach differ by what was
 * supplied as a design.
 */
export function AppShellHotspots() {
  const navigate = useNavigate()
  const session = useOutletContext<Session>()
  const [state, setState] = useState('idle')
  async function logout() {
    setState('pending')
    try {
      await signOut(session)
      navigate('/login', { replace: true })
    } catch { setState('error') }
  }

  return (
    <>
      <Hotspot label="Dashboard" {...SIDEBAR_RECTS.dashboard} onClick={() => navigate('/dashboard')} />
      <Hotspot
        label="Evidence Explorer"
        {...SIDEBAR_RECTS.evidenceExplorer}
        onClick={() => navigate('/evidence/source-releases')}
      />
      <Hotspot
        label="Genome Explorer"
        {...SIDEBAR_RECTS.genomeExplorer}
        onClick={() => navigate('/genome-explorer')}
      />
      <Hotspot
        label="Identity Investigation"
        {...SIDEBAR_RECTS.identityInvestigation}
        onClick={() => navigate('/identity-investigation')}
      />
      <Hotspot
        label="Research Cases"
        {...SIDEBAR_RECTS.researchCases}
        onClick={() => navigate('/research-cases')}
      />
      <Hotspot
        label="Research Analytics"
        {...SIDEBAR_RECTS.researchAnalytics}
        onClick={() => navigate('/research-analytics')}
      />
      {/* Only one supplied screenshot (Audit Event Details) shows this 7th
          sidebar item; it sits in empty background space on every other page,
          so the hotspot is harmless to keep here globally. */}
      <Hotspot label="Audit Events" {...SIDEBAR_RECTS.auditEvents} onClick={() => navigate('/audit-events')} />
      <Hotspot label="Sign Out" {...SIDEBAR_RECTS.signOut} disabled={state === 'pending'} onClick={logout} />
      {state === 'error' && <div role="alert" style={{position:'fixed',bottom:16,left:16,background:'white',padding:16,zIndex:99}}>
        Sign out failed. <button onClick={logout}>Retry</button>
      </div>}
      <Hotspot label="Account Menu" {...ACCOUNT_MENU_RECT} onClick={() => navigate('/account-profile')} />
    </>
  );
}
