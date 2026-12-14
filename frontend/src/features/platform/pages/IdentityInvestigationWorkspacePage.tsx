import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { BACK_BUTTON_RECT } from '../data/layoutRects';
import img from '../../../assets/platform/full/identity-investigation-workspace.png';

/**
 * This screenshot is a second render of the same Identity Investigation
 * screen (identical copy/labels to IdentityInvestigationPage, different
 * decorative illustration art). No navigation in any supplied design links to
 * it, so it is implemented pixel-exact at this direct URL only — not wired
 * into the sidebar, which still points at the original render.
 */
export function IdentityInvestigationWorkspacePage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Identity Investigation">
      <AppShellHotspots />
      <Hotspot label="Back to Investigation" {...BACK_BUTTON_RECT} onClick={() => navigate('/dashboard')} />
    </ScreenshotPage>
  );
}
