import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { WorkspaceTabsHotspots } from '../components/WorkspaceTabsHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { MODAL_CLOSE_X_RECT, TOPROW_BACK_RECT, WORKSPACE_TAB_RECTS_TOPROW } from '../data/layoutRects';
import img from '../../../assets/platform/full/evidence-detach-modal.png';

export function EvidenceDetachPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Detach Evidence">
      <AppShellHotspots />
      <WorkspaceTabsHotspots rects={WORKSPACE_TAB_RECTS_TOPROW} />
      <Hotspot label="Back to Case Overview" {...TOPROW_BACK_RECT} onClick={() => navigate('/research-cases/overview')} />
      <Hotspot label="Close detach evidence" {...MODAL_CLOSE_X_RECT} onClick={() => navigate('/research-cases/evidence')} />
      <Hotspot label="Cancel" left={865} top={772} width={150} height={42} onClick={() => navigate('/research-cases/evidence')} />
      <Hotspot label="Detach Evidence" disabled left={1040} top={772} width={210} height={42} />
      {/* No design was supplied for "Attach Evidence", so that button stays
          visually present but non-functional. */}
      <Hotspot label="Attach Evidence" disabled left={1410} top={370} width={215} height={42} />
    </ScreenshotPage>
  );
}
