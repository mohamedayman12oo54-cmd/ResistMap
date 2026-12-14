import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { WorkspaceTabsHotspots } from '../components/WorkspaceTabsHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { MODAL_CLOSE_X_RECT, TOPROW_BACK_RECT, WORKSPACE_TAB_RECTS_TOPROW } from '../data/layoutRects';
import img from '../../../assets/platform/full/case-archive-modal.png';

/**
 * This screenshot shows a second render of the Research Case Overview page —
 * with a "Case Actions" panel (Edit Case / Archive Case / Manage Members /
 * Case Reports) in place of the "Research context" panel used on the
 * original Overview screenshot — with the Archive confirmation dialog open.
 * No design supplied a clean (dialog-closed) version of this Case Actions
 * variant, so it is implemented here exactly as supplied, reachable from the
 * original Overview page, with Edit/Manage/Reports wired to their real pages.
 */
export function ResearchCaseArchivePage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Archive Research Case">
      <AppShellHotspots />
      <WorkspaceTabsHotspots rects={WORKSPACE_TAB_RECTS_TOPROW} />
      <Hotspot label="Back to Research Cases" {...TOPROW_BACK_RECT} onClick={() => navigate('/research-cases')} />
      <Hotspot label="Close archive research case" {...MODAL_CLOSE_X_RECT} onClick={() => navigate('/research-cases/overview')} />
      <Hotspot label="Cancel" left={865} top={770} width={150} height={42} onClick={() => navigate('/research-cases/overview')} />
      <Hotspot label="Archive Case" disabled left={1040} top={770} width={210} height={42} />
      <Hotspot label="Edit Case" left={1358} top={452} width={280} height={42} onClick={() => navigate('/research-cases/edit')} />
      <Hotspot label="Manage Members" left={1358} top={605} width={280} height={42} onClick={() => navigate('/research-cases/members')} />
      <Hotspot label="Case Reports" left={1358} top={695} width={280} height={42} onClick={() => navigate('/research-cases/reports')} />
    </ScreenshotPage>
  );
}
