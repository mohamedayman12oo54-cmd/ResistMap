import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { SMALL_BACK_BUTTON_RECT } from '../data/layoutRects';
import img from '../../../assets/platform/full/evidence-ast-observation-detail.png';

export function EvidenceAstObservationDetailPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — AST Observation Details">
      <AppShellHotspots />
      <Hotspot
        label="Back to AST Observations"
        {...SMALL_BACK_BUTTON_RECT}
        onClick={() => navigate('/evidence/ast-observations')}
      />
    </ScreenshotPage>
  );
}
