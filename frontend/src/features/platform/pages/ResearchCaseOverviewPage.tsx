import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { WorkspaceTabsHotspots } from '../components/WorkspaceTabsHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { BACK_BUTTON_RECT } from '../data/layoutRects';
import img from '../../../assets/platform/full/research-case-overview.png';

export function ResearchCaseOverviewPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Research Case Overview">
      <AppShellHotspots />
      <WorkspaceTabsHotspots />
      <Hotspot label="Back to Research Cases" {...BACK_BUTTON_RECT} onClick={() => navigate('/research-cases')} />
      {/* No clean (dialog-closed) screenshot was supplied for the "Case
          Actions" panel variant of this page (Edit Case / Archive Case /
          Manage Members / Case Reports) — only the Archive-dialog-open
          screenshot was. The unused info-bullet area here opens it. */}
      <Hotspot
        label="View Case Actions (sample)"
        left={1020}
        top={455}
        width={630}
        height={140}
        onClick={() => navigate('/research-cases/archive')}
      />
    </ScreenshotPage>
  );
}
