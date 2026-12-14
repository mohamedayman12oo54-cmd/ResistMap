import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { BACK_BUTTON_RECT } from '../data/layoutRects';
import img from '../../../assets/platform/full/research-case-new.png';

export function ResearchCaseNewPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Create Research Case">
      <AppShellHotspots />
      <Hotspot label="Back to Research Cases" {...BACK_BUTTON_RECT} onClick={() => navigate('/research-cases')} />
      <Hotspot label="Cancel" left={355} top={783} width={160} height={48} onClick={() => navigate('/research-cases')} />
      <Hotspot label="Create Research Case" disabled left={853} top={783} width={330} height={48} />
    </ScreenshotPage>
  );
}
