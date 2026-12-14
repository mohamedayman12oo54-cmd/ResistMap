import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { WorkspaceTabsHotspots } from '../components/WorkspaceTabsHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { BACK_BUTTON_RECT, PRIMARY_ACTION_RECT } from '../data/layoutRects';
import img from '../../../assets/platform/full/research-disputes-list.png';

export function ResearchDisputesListPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Research Disputes">
      <AppShellHotspots />
      <WorkspaceTabsHotspots />
      <Hotspot label="Back to Research Cases" {...BACK_BUTTON_RECT} onClick={() => navigate('/research-cases')} />
      <Hotspot label="Add Dispute" {...PRIMARY_ACTION_RECT} onClick={() => navigate('/research-cases/disputes/new')} />
    </ScreenshotPage>
  );
}
