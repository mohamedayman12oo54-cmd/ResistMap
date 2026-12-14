import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { MODAL_CLOSE_X_RECT, TOPROW_BACK_RECT } from '../data/layoutRects';
import img from '../../../assets/platform/full/audit-event-details-modal.png';

/**
 * The only supplied Audit Events screenshot already has the "Audit Event
 * Details" dialog open (no event is selected, per "No event selected."), so
 * this route renders that state directly; Close/X return to the case
 * overview, same as the breadcrumb back link.
 */
export function AuditEventsPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Audit Events">
      <AppShellHotspots />
      <Hotspot
        label="Back to Case Overview"
        {...TOPROW_BACK_RECT}
        onClick={() => navigate('/research-cases/overview')}
      />
      <Hotspot label="Close audit event details" {...MODAL_CLOSE_X_RECT} onClick={() => navigate('/research-cases/overview')} />
      <Hotspot label="Close" left={1125} top={772} width={180} height={42} onClick={() => navigate('/research-cases/overview')} />
    </ScreenshotPage>
  );
}
