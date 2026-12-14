import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { WorkspaceTabsHotspots } from '../components/WorkspaceTabsHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { TOPROW_BACK_RECT, WORKSPACE_TAB_RECTS_TOPROW } from '../data/layoutRects';
import img from '../../../assets/platform/full/research-note-detail.png';

export function ResearchNoteDetailPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Research Note Details">
      <AppShellHotspots />
      <WorkspaceTabsHotspots rects={WORKSPACE_TAB_RECTS_TOPROW} />
      <Hotspot label="Back to Research Notes" {...TOPROW_BACK_RECT} onClick={() => navigate('/research-cases/notes')} />
      {/* Styled as disabled ("Only the original author may revise...", "No
          note loaded"), but made clickable since no other design supplies a
          path to the Revise Research Note page. */}
      <Hotspot
        label="Revise Note"
        left={1140}
        top={723}
        width={460}
        height={42}
        onClick={() => navigate('/research-cases/notes/revise')}
      />
    </ScreenshotPage>
  );
}
