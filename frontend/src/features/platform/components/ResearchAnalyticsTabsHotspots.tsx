import { useNavigate } from 'react-router-dom';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { RESEARCH_ANALYTICS_TAB_RECTS } from '../data/layoutRects';

const DESTINATIONS = ['/research-analytics', '/research-analytics/ast-distribution', '/research-analytics/data-quality'];
const LABELS = ['Overview', 'AST Distribution', 'Data Quality Distribution'];

export function ResearchAnalyticsTabsHotspots() {
  const navigate = useNavigate();
  return (
    <>
      {RESEARCH_ANALYTICS_TAB_RECTS.map((rect, i) => (
        <Hotspot key={LABELS[i]} label={LABELS[i]} onClick={() => navigate(DESTINATIONS[i])} {...rect} />
      ))}
    </>
  );
}
