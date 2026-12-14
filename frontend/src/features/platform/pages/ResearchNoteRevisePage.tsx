import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { WorkspaceTabsHotspots } from '../components/WorkspaceTabsHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { TOPROW_BACK_RECT, WORKSPACE_TAB_RECTS_TOPROW } from '../data/layoutRects';
import img from '../../../assets/platform/full/research-note-revise.png';

export function ResearchNoteRevisePage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Revise Research Note">
      <AppShellHotspots />
      <WorkspaceTabsHotspots rects={WORKSPACE_TAB_RECTS_TOPROW} />
      <Hotspot
        label="Back to Research Note Details"
        {...TOPROW_BACK_RECT}
        onClick={() => navigate('/research-cases/notes/detail')}
      />
      <Hotspot label="Cancel" left={1125} top={765} width={215} height={42} onClick={() => navigate('/research-cases/notes/detail')} />
      <Hotspot label="Save Revision" disabled left={1360} top={765} width={250} height={42} />
    </ScreenshotPage>
  );
}
