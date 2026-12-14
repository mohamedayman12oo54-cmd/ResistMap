import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { WorkspaceTabsHotspots } from '../components/WorkspaceTabsHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { BACK_BUTTON_RECT } from '../data/layoutRects';
import img from '../../../assets/platform/full/research-notes-sample.png';

export function ResearchNotesSamplePage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Research Notes (case loaded)">
      <AppShellHotspots />
      <WorkspaceTabsHotspots />
      <Hotspot label="Back to Research Cases" {...BACK_BUTTON_RECT} onClick={() => navigate('/research-cases')} />
      <Hotspot label="Add Note" left={985} top={452} width={175} height={42} onClick={() => navigate('/research-cases/notes/new')} />
      <Hotspot label="Initial Review" left={345} top={595} width={790} height={65} onClick={() => navigate('/research-cases/notes/detail')} />
      <Hotspot label="Eligibility Decision" left={345} top={683} width={790} height={65} onClick={() => navigate('/research-cases/notes/detail')} />
      <Hotspot label="Next Steps" left={345} top={765} width={790} height={65} onClick={() => navigate('/research-cases/notes/detail')} />
    </ScreenshotPage>
  );
}
