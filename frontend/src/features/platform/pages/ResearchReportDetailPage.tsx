import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { WorkspaceTabsHotspots } from '../components/WorkspaceTabsHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { BACK_BUTTON_RECT } from '../data/layoutRects';
import img from '../../../assets/platform/full/research-report-detail.png';

export function ResearchReportDetailPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Research Report Details">
      <AppShellHotspots />
      <WorkspaceTabsHotspots />
      <Hotspot label="Back to Research Reports" {...BACK_BUTTON_RECT} onClick={() => navigate('/research-cases/reports')} />
      {/* No actionable button was supplied on this screenshot for disclosure
          review, so the "Disclosure Status" card itself opens the sample
          Disclosure Assessment page. */}
      <Hotspot
        label="Assess Disclosure (sample)"
        left={1113}
        top={555}
        width={420}
        height={95}
        onClick={() => navigate('/research-cases/reports/disclosure')}
      />
    </ScreenshotPage>
  );
}
