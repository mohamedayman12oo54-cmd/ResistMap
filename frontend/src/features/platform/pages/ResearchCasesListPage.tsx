import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import img from '../../../assets/platform/full/research-cases-list.png';

export function ResearchCasesListPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Research Cases">
      <AppShellHotspots />
      <Hotspot
        label="Create Research Case"
        left={960}
        top={368}
        width={275}
        height={42}
        onClick={() => navigate('/research-cases/new')}
      />
      {/* No case row design was supplied for this empty state, so the
          empty-state tile itself opens the sample Research Case workspace —
          the only way to reach it, same pattern used elsewhere for sample pages. */}
      <Hotspot
        label="View Research Case (sample)"
        left={340}
        top={530}
        width={940}
        height={275}
        onClick={() => navigate('/research-cases/overview')}
      />
    </ScreenshotPage>
  );
}
