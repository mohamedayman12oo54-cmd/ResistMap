import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { ResearchAnalyticsTabsHotspots } from '../components/ResearchAnalyticsTabsHotspots';
import img from '../../../assets/platform/full/research-analytics-overview.png';

export function ResearchAnalyticsOverviewPage() {
  return (
    <ScreenshotPage src={img} alt="ResistMap — Research Analytics — Overview">
      <AppShellHotspots />
      <ResearchAnalyticsTabsHotspots />
    </ScreenshotPage>
  );
}
