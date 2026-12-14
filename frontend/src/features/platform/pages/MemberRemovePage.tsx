import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { WorkspaceTabsHotspots } from '../components/WorkspaceTabsHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { MODAL_CLOSE_X_RECT, TOPROW_BACK_RECT, WORKSPACE_TAB_RECTS_TOPROW } from '../data/layoutRects';
import img from '../../../assets/platform/full/member-remove-modal.png';

export function MemberRemovePage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Remove Case Member">
      <AppShellHotspots />
      <WorkspaceTabsHotspots rects={WORKSPACE_TAB_RECTS_TOPROW} />
      <Hotspot label="Back to Case Overview" {...TOPROW_BACK_RECT} onClick={() => navigate('/research-cases/overview')} />
      <Hotspot label="Close remove case member" {...MODAL_CLOSE_X_RECT} onClick={() => navigate('/research-cases/members')} />
      <Hotspot label="Cancel" left={860} top={772} width={150} height={42} onClick={() => navigate('/research-cases/members')} />
      <Hotspot label="Remove Member" disabled left={1030} top={772} width={225} height={42} />
      <Hotspot label="Add Member" left={1410} top={370} width={215} height={42} onClick={() => navigate('/research-cases/members/add')} />
    </ScreenshotPage>
  );
}
