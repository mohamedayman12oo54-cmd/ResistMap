import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { EvidenceTabsHotspots } from '../components/EvidenceTabsHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import img from '../../../assets/platform/full/evidence-ast-observations.png';

export function EvidenceAstObservationsPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Evidence Explorer — AST Observations">
      <AppShellHotspots />
      <EvidenceTabsHotspots />
      {/* No observation-row design was supplied for this empty state, so the
          empty-state tile itself opens the sample AST Observation Details page. */}
      <Hotspot
        label="View AST Observation Details (sample)"
        left={340}
        top={610}
        width={775}
        height={200}
        onClick={() => navigate('/evidence/ast-observations/detail')}
      />
    </ScreenshotPage>
  );
}
