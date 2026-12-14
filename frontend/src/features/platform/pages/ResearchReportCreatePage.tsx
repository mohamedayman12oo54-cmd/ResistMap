import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { WorkspaceTabsHotspots } from '../components/WorkspaceTabsHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { MODAL_CLOSE_X_RECT, TOPROW_BACK_RECT, WORKSPACE_TAB_RECTS_TOPROW } from '../data/layoutRects';
import img from '../../../assets/platform/full/research-report-create-modal.png';

export function ResearchReportCreatePage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Create Report Draft">
      <AppShellHotspots />
      <WorkspaceTabsHotspots rects={WORKSPACE_TAB_RECTS_TOPROW} />
      <Hotspot label="Back to Case Overview" {...TOPROW_BACK_RECT} onClick={() => navigate('/research-cases/overview')} />
      <Hotspot label="Close create report draft" {...MODAL_CLOSE_X_RECT} onClick={() => navigate('/research-cases/reports')} />
      <Hotspot label="Cancel" left={845} top={773} width={145} height={42} onClick={() => navigate('/research-cases/reports')} />
      <Hotspot label="Create Report Draft" disabled left={1012} top={773} width={245} height={42} />
    </ScreenshotPage>
  );
}
