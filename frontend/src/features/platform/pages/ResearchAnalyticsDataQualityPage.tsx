import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { ResearchAnalyticsTabsHotspots } from '../components/ResearchAnalyticsTabsHotspots';
import img from '../../../assets/platform/full/research-analytics-data-quality.png';

export function ResearchAnalyticsDataQualityPage() {
  return (
    <ScreenshotPage src={img} alt="ResistMap — Research Analytics — Data Quality Distribution">
      <AppShellHotspots />
      <ResearchAnalyticsTabsHotspots />
    </ScreenshotPage>
  );
}
