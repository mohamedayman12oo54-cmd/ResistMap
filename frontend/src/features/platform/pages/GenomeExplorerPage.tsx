import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import img from '../../../assets/platform/full/genome-explorer.png';

export function GenomeExplorerPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Genome Explorer">
      <AppShellHotspots />
      {/* No genome-record row design was supplied, so the empty-state tile
          itself opens the sample Genome Details page — the only way to reach
          it, same pattern used for Notes/Reports/Disputes samples. */}
      <Hotspot
        label="View Genome Details (sample)"
        left={340}
        top={565}
        width={775}
        height={235}
        onClick={() => navigate('/genome-explorer/details')}
      />
    </ScreenshotPage>
  );
}
