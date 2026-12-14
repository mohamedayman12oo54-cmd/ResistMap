import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { EvidenceTabsHotspots } from '../components/EvidenceTabsHotspots';
import img from '../../../assets/platform/full/evidence-explorer-sources.png';

export function EvidenceSourcesPage() {
  return (
    <ScreenshotPage src={img} alt="ResistMap — Evidence Explorer — Sources">
      <AppShellHotspots />
      <EvidenceTabsHotspots />
    </ScreenshotPage>
  );
}
