import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { SMALL_BACK_BUTTON_RECT } from '../data/layoutRects';
import img from '../../../assets/platform/full/genome-details.png';

export function GenomeDetailsPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Genome Details">
      <AppShellHotspots />
      <Hotspot
        label="Back to Genome Explorer"
        {...SMALL_BACK_BUTTON_RECT}
        onClick={() => navigate('/genome-explorer')}
      />
    </ScreenshotPage>
  );
}
