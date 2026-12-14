import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { WorkspaceTabsHotspots } from '../components/WorkspaceTabsHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { TOPROW_BACK_RECT, WORKSPACE_TAB_RECTS_TOPROW } from '../data/layoutRects';
import img from '../../../assets/platform/full/research-case-edit.png';

export function ResearchCaseEditPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Edit Research Case">
      <AppShellHotspots />
      <WorkspaceTabsHotspots rects={WORKSPACE_TAB_RECTS_TOPROW} />
      <Hotspot label="Back to Case Overview" {...TOPROW_BACK_RECT} onClick={() => navigate('/research-cases/overview')} />
      <Hotspot label="Cancel" left={1125} top={800} width={165} height={42} onClick={() => navigate('/research-cases/overview')} />
      <Hotspot label="Save Changes" disabled left={1360} top={800} width={210} height={42} />
    </ScreenshotPage>
  );
}
