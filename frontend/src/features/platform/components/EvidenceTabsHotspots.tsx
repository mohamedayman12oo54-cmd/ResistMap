import { useNavigate } from 'react-router-dom';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { EVIDENCE_TAB_RECTS } from '../data/layoutRects';

const DESTINATIONS = [
  '/evidence/sources',
  '/evidence/source-releases',
  '/evidence/source-records',
  '/evidence/ast-observations',
];

const LABELS = ['Sources', 'Source Releases', 'Source Records', 'AST Observations'];

export function EvidenceTabsHotspots() {
  const navigate = useNavigate();
  return (
    <>
      {EVIDENCE_TAB_RECTS.map((rect, i) => (
        <Hotspot
          key={LABELS[i]}
          label={LABELS[i]}
          disabled={!DESTINATIONS[i]}
          onClick={() => DESTINATIONS[i] && navigate(DESTINATIONS[i]!)}
          {...rect}
        />
      ))}
    </>
  );
}
