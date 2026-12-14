import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { BACK_BUTTON_RECT } from '../data/layoutRects';
import img from '../../../assets/platform/full/evidence-source-record-detail.png';

export function EvidenceSourceRecordDetailPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Source Record Details">
      <AppShellHotspots />
      <Hotspot label="Back to Source Records" {...BACK_BUTTON_RECT} onClick={() => navigate('/evidence/source-releases')} />
    </ScreenshotPage>
  );
}
