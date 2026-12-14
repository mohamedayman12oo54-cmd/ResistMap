import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { WorkspaceTabsHotspots } from '../components/WorkspaceTabsHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { BACK_BUTTON_RECT } from '../data/layoutRects';
import img from '../../../assets/platform/full/research-case-comparison.png';

export function ResearchCaseComparisonPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Evidence Comparison Selection">
      <AppShellHotspots />
      <WorkspaceTabsHotspots />
      <Hotspot label="Back to Research Cases" {...BACK_BUTTON_RECT} onClick={() => navigate('/research-cases')} />
      <Hotspot label="Cancel" left={360} top={793} width={145} height={42} onClick={() => navigate('/research-cases/overview')} />
      <Hotspot label="Compare Evidence" disabled left={938} top={793} width={245} height={42} />
    </ScreenshotPage>
  );
}
