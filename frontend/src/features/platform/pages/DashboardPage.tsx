import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import img from '../../../assets/platform/full/dashboard.png';

export function DashboardPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Research Dashboard">
      <AppShellHotspots />
      <Hotspot
        label="Explore Evidence"
        left={1153}
        top={548}
        width={452}
        height={38}
        onClick={() => navigate('/evidence/source-releases')}
      />
      <Hotspot
        label="Investigate Identity"
        left={1153}
        top={592}
        width={452}
        height={38}
        onClick={() => navigate('/identity-investigation')}
      />
      <Hotspot
        label="Create Research Case"
        left={1153}
        top={637}
        width={452}
        height={38}
        onClick={() => navigate('/research-cases/new')}
      />
    </ScreenshotPage>
  );
}
