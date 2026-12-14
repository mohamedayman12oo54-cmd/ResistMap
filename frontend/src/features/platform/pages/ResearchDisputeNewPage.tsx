import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { WorkspaceTabsHotspots } from '../components/WorkspaceTabsHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import img from '../../../assets/platform/full/research-dispute-new.png';

export function ResearchDisputeNewPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Add Research Dispute">
      <AppShellHotspots />
      <WorkspaceTabsHotspots />
      <Hotspot
        label="Back to Research Disputes"
        left={333}
        top={283}
        width={320}
        height={55}
        onClick={() => navigate('/research-cases/disputes')}
      />
      <Hotspot
        label="Cancel"
        left={352}
        top={812}
        width={150}
        height={48}
        onClick={() => navigate('/research-cases/disputes')}
      />
      <Hotspot label="Add Dispute" disabled left={1000} top={812} width={200} height={48} />
    </ScreenshotPage>
  );
}
