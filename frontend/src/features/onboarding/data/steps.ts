export interface OnboardingStep {
  id: string;
  index: number;
  navLabel: string;
  badge: string;
  headingTop: string;
  headingBottom: string;
  description: string;
  note: string;
  illustration: string;
  continueLabel: string;
}

export const TOTAL_STEPS = 5;

export const ONBOARDING_STEPS: OnboardingStep[] = [
  {
    id: 'welcome',
    index: 1,
    navLabel: 'Welcome',
    badge: 'YOUR RESEARCH JOURNEY • STEP 1 OF 5',
    headingTop: 'Welcome to',
    headingBottom: 'ResistMap.',
    description:
      'Explore antimicrobial resistance evidence, investigate reported relationships, and organize your research with clarity.',
    note: 'Research use only. Access depends on your assigned permissions.',
    illustration: 'welcome',
    continueLabel: 'Continue',
  },
  {
    id: 'explore-evidence',
    index: 2,
    navLabel: 'Explore Evidence',
    badge: 'YOUR RESEARCH JOURNEY • STEP 2 OF 5',
    headingTop: 'Explore research',
    headingBottom: 'evidence.',
    description:
      'Discover source records, laboratory observations, and their documented context.',
    note: 'Evidence availability depends on your assigned permissions.',
    illustration: 'explore',
    continueLabel: 'Continue',
  },
  {
    id: 'investigate',
    index: 3,
    navLabel: 'Investigate',
    badge: 'YOUR RESEARCH JOURNEY • STEP 3 OF 5',
    headingTop: 'Investigate reported',
    headingBottom: 'relationships.',
    description:
      'Examine reported identifiers, source context, and potential relationships across research records.',
    note: 'Candidate relationships do not establish confirmed biological identity.',
    illustration: 'investigate',
    continueLabel: 'Continue',
  },
  {
    id: 'research-cases',
    index: 4,
    navLabel: 'Research Cases',
    badge: 'YOUR RESEARCH JOURNEY • STEP 4 OF 5',
    headingTop: 'Create research',
    headingBottom: 'cases.',
    description:
      'Organize relevant evidence around a defined research question. Keep observations, source context, and research interpretations connected.',
    note: 'Case access and evidence use depend on applicable permissions.',
    illustration: 'cases',
    continueLabel: 'Continue',
  },
  {
    id: 'get-started',
    index: 5,
    navLabel: 'Get Started',
    badge: 'YOUR RESEARCH JOURNEY • STEP 5 OF 5',
    headingTop: 'Start your',
    headingBottom: 'research journey.',
    description:
      'Explore available evidence, investigate reported relationships, and organize your research within your authorized workspace.',
    note: 'Research use only. Access depends on your assigned permissions.',
    illustration: 'finale',
    continueLabel: 'Go to Dashboard',
  },
];
