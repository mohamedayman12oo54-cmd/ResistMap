import { useNavigate } from 'react-router-dom';
import { Hotspot, type Rect } from '../../onboarding/components/HotspotLayer';
import { WORKSPACE_TAB_RECTS } from '../data/layoutRects';

const DESTINATIONS = [
  '/research-cases/overview', // Overview
  '/research-cases/evidence', // Evidence
  '/research-cases/members', // Members
  '/research-cases/eligibility', // Eligibility
  '/research-cases/comparison', // Comparison
  '/research-cases/notes', // Notes
  '/research-cases/disputes', // Disputes
  '/research-cases/reports', // Reports
];

const LABELS = ['Overview', 'Evidence', 'Members', 'Eligibility', 'Comparison', 'Notes', 'Disputes', 'Reports'];

export function WorkspaceTabsHotspots({ rects = WORKSPACE_TAB_RECTS }: { rects?: Rect[] }) {
  const navigate = useNavigate();
  return (
    <>
      {rects.map((rect, i) => (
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
