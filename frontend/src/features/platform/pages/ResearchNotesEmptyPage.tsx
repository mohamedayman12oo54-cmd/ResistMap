import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { WorkspaceTabsHotspots } from '../components/WorkspaceTabsHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { BACK_BUTTON_RECT, PRIMARY_ACTION_RECT } from '../data/layoutRects';
import img from '../../../assets/platform/full/research-notes-empty.png';

export function ResearchNotesEmptyPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Research Notes">
      <AppShellHotspots />
      <WorkspaceTabsHotspots />
      <Hotspot label="Back to Research Cases" {...BACK_BUTTON_RECT} onClick={() => navigate('/research-cases')} />
      <Hotspot label="Add Note" {...PRIMARY_ACTION_RECT} onClick={() => navigate('/research-cases/notes/new')} />
      {/* The empty-state tile itself opens the populated sample Notes list,
          since "Add Note" now rightly opens the real Add Note form instead. */}
      <Hotspot
        label="View Research Notes (sample)"
        left={340}
        top={565}
        width={940}
        height={235}
        onClick={() => navigate('/research-cases/notes/sample')}
      />
    </ScreenshotPage>
  );
}
