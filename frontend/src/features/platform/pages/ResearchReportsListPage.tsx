import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { WorkspaceTabsHotspots } from '../components/WorkspaceTabsHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { BACK_BUTTON_RECT, PRIMARY_ACTION_RECT } from '../data/layoutRects';
import img from '../../../assets/platform/full/research-reports-list.png';

export function ResearchReportsListPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Research Reports">
      <AppShellHotspots />
      <WorkspaceTabsHotspots />
      <Hotspot label="Back to Research Cases" {...BACK_BUTTON_RECT} onClick={() => navigate('/research-cases')} />
      <Hotspot
        label="Create Report Draft"
        {...PRIMARY_ACTION_RECT}
        onClick={() => navigate('/research-cases/reports/create')}
      />
      {/* No report-row design was supplied for this empty state, so the
          empty-state tile itself opens the sample Report Details page. */}
      <Hotspot
        label="View Research Report (sample)"
        left={340}
        top={565}
        width={940}
        height={235}
        onClick={() => navigate('/research-cases/reports/sample')}
      />
    </ScreenshotPage>
  );
}
