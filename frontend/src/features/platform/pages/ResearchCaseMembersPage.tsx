import { useNavigate } from 'react-router-dom';
import { ScreenshotPage } from '../components/ScreenshotPage';
import { AppShellHotspots } from '../components/AppShellHotspots';
import { WorkspaceTabsHotspots } from '../components/WorkspaceTabsHotspots';
import { Hotspot } from '../../onboarding/components/HotspotLayer';
import { BACK_BUTTON_RECT } from '../data/layoutRects';
import img from '../../../assets/platform/full/research-case-members.png';

export function ResearchCaseMembersPage() {
  const navigate = useNavigate();
  return (
    <ScreenshotPage src={img} alt="ResistMap — Case Members &amp; Permissions">
      <AppShellHotspots />
      <WorkspaceTabsHotspots />
      <Hotspot label="Back to Research Cases" {...BACK_BUTTON_RECT} onClick={() => navigate('/research-cases')} />
      <Hotspot label="Add Member" left={948} top={458} width={165} height={38} onClick={() => navigate('/research-cases/members/add')} />
      {/* No member-row design was supplied for this empty state, so the
          empty-state tile itself opens the sample Manage Role / Remove
          Member dialogs — split across the tile since both need a trigger. */}
      <Hotspot
        label="Manage Member Role (sample)"
        left={340}
        top={610}
        width={385}
        height={190}
        onClick={() => navigate('/research-cases/members/manage')}
      />
      <Hotspot
        label="Remove Case Member (sample)"
        left={730}
        top={610}
        width={385}
        height={190}
        onClick={() => navigate('/research-cases/members/remove')}
      />
    </ScreenshotPage>
  );
}
