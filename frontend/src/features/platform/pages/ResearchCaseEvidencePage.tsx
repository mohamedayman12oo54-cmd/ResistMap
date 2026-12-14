import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { WorkspaceTabsHotspots } from '../components/WorkspaceTabsHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { BACK_BUTTON_RECT } from '../data/layoutRects';
import img from '../../../assets/platform/full/research-case-evidence-workspace.png';

export function ResearchCaseEvidencePage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Case Evidence Workspace">
      <AppShellHotspots />
      <WorkspaceTabsHotspots />
      <Hotspot label="Back to Research Cases" {...BACK_BUTTON_RECT} onClick={() => navigate('/research-cases')} />
      {/* No attached-evidence row design was supplied, so the empty-state
          tile itself opens the sample Detach Evidence dialog. */}
      <Hotspot
        label="Detach Evidence (sample)"
        left={345}
        top={565}
        width={935}
        height={220}
        onClick={() => navigate('/research-cases/evidence/detach')}
      />
    </ScreenshotPage>
  );
}
