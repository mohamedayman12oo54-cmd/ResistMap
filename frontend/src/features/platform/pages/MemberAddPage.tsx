import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { WorkspaceTabsHotspots } from '../components/WorkspaceTabsHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { MODAL_CLOSE_X_RECT, TOPROW_BACK_RECT, WORKSPACE_TAB_RECTS_TOPROW } from '../data/layoutRects';
import img from '../../../assets/platform/full/member-add-modal.png';

export function MemberAddPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Add Case Member">
      <AppShellHotspots />
      <WorkspaceTabsHotspots rects={WORKSPACE_TAB_RECTS_TOPROW} />
      <Hotspot label="Back to Case Overview" {...TOPROW_BACK_RECT} onClick={() => navigate('/research-cases/overview')} />
      <Hotspot label="Close add case member" {...MODAL_CLOSE_X_RECT} onClick={() => navigate('/research-cases/members')} />
      <Hotspot label="Cancel" left={888} top={772} width={145} height={42} onClick={() => navigate('/research-cases/members')} />
      <Hotspot label="Add Member" disabled left={1060} top={772} width={190} height={42} />
    </ScreenshotPage>
  );
}
