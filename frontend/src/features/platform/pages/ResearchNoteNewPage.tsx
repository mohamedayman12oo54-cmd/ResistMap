import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { WorkspaceTabsHotspots } from '../components/WorkspaceTabsHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { SMALL_BACK_BUTTON_RECT } from '../data/layoutRects';
import img from '../../../assets/platform/full/research-note-new.png';

export function ResearchNoteNewPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Add Research Note">
      <AppShellHotspots />
      <WorkspaceTabsHotspots />
      <Hotspot
        label="Back to Research Notes"
        {...SMALL_BACK_BUTTON_RECT}
        onClick={() => navigate('/research-cases/notes')}
      />
      <Hotspot label="Cancel" left={360} top={818} width={140} height={42} onClick={() => navigate('/research-cases/notes')} />
      <Hotspot label="Add Note" disabled left={1040} top={818} width={190} height={42} />
    </ScreenshotPage>
  );
}
