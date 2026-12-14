import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { WorkspaceTabsHotspots } from '../components/WorkspaceTabsHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import img from '../../../assets/platform/full/research-report-disclosure-assessment.png';

export function ResearchReportDisclosureAssessmentPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Disclosure Assessment">
      <AppShellHotspots />
      <WorkspaceTabsHotspots />
      <Hotspot
        label="Back to Research Report Details"
        left={330}
        top={300}
        width={350}
        height={42}
        onClick={() => navigate('/research-cases/reports/sample')}
      />
      <Hotspot label="Cancel" left={360} top={675} width={145} height={42} onClick={() => navigate('/research-cases/reports/sample')} />
      <Hotspot label="Record Assessment" disabled left={890} top={675} width={245} height={42} />
    </ScreenshotPage>
  );
}
