import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { BACK_BUTTON_RECT } from '../data/layoutRects';
import img from '../../../assets/platform/full/identity-investigation.png';

export function IdentityInvestigationPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Identity Investigation Results">
      <AppShellHotspots />
      <Hotspot label="Back to Investigation" {...BACK_BUTTON_RECT} onClick={() => navigate('/dashboard')} />
    </ScreenshotPage>
  );
}
