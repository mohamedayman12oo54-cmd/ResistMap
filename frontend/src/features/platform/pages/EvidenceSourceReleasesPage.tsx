import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { EvidenceTabsHotspots } from '../components/EvidenceTabsHotspots';
import img from '../../../assets/platform/full/evidence-source-releases.png';

export function EvidenceSourceReleasesPage() {
  return (
    <ScreenshotPage src={img} alt="ResistMap — Evidence Explorer — Source Releases">
      <AppShellHotspots />
      <EvidenceTabsHotspots />
    </ScreenshotPage>
  );
}
