import { useMemo } from 'react';
import { useNavigate, useParams } from 'react-router-dom';
import { ONBOARDING_STEPS, TOTAL_STEPS } from '../data/steps';
import { Hotspot } from '../components/HotspotLayer';

import welcomeImg from '../../../assets/onboarding/full/welcome.png';
import exploreImg from '../../../assets/onboarding/full/explore.png';
import investigateImg from '../../../assets/onboarding/full/investigate.png';
import casesImg from '../../../assets/onboarding/full/cases.png';
import finaleImg from '../../../assets/onboarding/full/finale.png';

const ILLUSTRATIONS: Record<string, string> = {
  welcome: welcomeImg,
  explore: exploreImg,
  investigate: investigateImg,
  cases: casesImg,
  finale: finaleImg,
};

// Hotspot coordinates measured against the 1672x941 source screenshots.
const STEPPER_CENTERS_X = [313, 578, 837, 1102, 1362];
const STEPPER_CY = 132;
const DOT_CENTERS_X = [752, 793, 834, 875, 916];
const DOT_CY = 860;

export function OnboardingPage() {
  const params = useParams<{ stepIndex?: string }>();
  const navigate = useNavigate();

  const currentIndex = useMemo(() => {
    const parsed = Number(params.stepIndex ?? 1);
    if (!Number.isInteger(parsed) || parsed < 1 || parsed > TOTAL_STEPS) return 1;
    return parsed;
  }, [params.stepIndex]);

  const step = ONBOARDING_STEPS[currentIndex - 1];
  const isFirst = currentIndex === 1;
  const isLast = currentIndex === TOTAL_STEPS;

  const goTo = (index: number) => {
    const clamped = Math.min(Math.max(index, 1), TOTAL_STEPS);
    navigate(`/onboarding/${clamped}`);
  };

  const handleContinue = () => {
    if (isLast) {
      navigate('/dashboard');
    } else {
      goTo(currentIndex + 1);
    }
  };

  const continueRect = isLast
    ? { left: 1272, top: 836, width: 330, height: 56 }
    : { left: 1310, top: 837, width: 278, height: 55 };

  return (
    <div className="flex h-dvh w-full items-center justify-center overflow-hidden bg-[#fdf3ee]">
      <div className="relative" style={{ width: 'min(100vw, calc(100dvh * 1672 / 941))', aspectRatio: '1672 / 941' }}>
        <img
          src={ILLUSTRATIONS[step.illustration]}
          alt={`${step.navLabel} — ResistMap onboarding`}
          className="h-full w-full select-none object-contain"
          draggable={false}
        />

        {/* Skip Tour */}
        <Hotspot
          label="Skip Tour"
          left={1450}
          top={19}
          width={175}
          height={47}
          onClick={() => navigate('/dashboard')}
        />

        {/* Stepper nav icons */}
        {ONBOARDING_STEPS.map((s, i) => (
          <Hotspot
            key={s.id}
            label={s.navLabel}
            left={STEPPER_CENTERS_X[i] - 85}
            top={STEPPER_CY - 37}
            width={170}
            height={110}
            onClick={() => goTo(s.index)}
          />
        ))}

        {/* Progress dots */}
        {DOT_CENTERS_X.map((cx, i) => (
          <Hotspot
            key={i}
            label={`Go to step ${i + 1}`}
            left={cx - 18}
            top={DOT_CY - 15}
            width={36}
            height={32}
            shape="circle"
            onClick={() => goTo(i + 1)}
          />
        ))}

        {/* Back */}
        <Hotspot
          label="Back"
          left={68}
          top={837}
          width={210}
          height={55}
          disabled={isFirst}
          onClick={() => goTo(currentIndex - 1)}
        />

        {/* Continue / Go to Dashboard */}
        <Hotspot label={step.continueLabel} onClick={handleContinue} {...continueRect} />
      </div>
    </div>
  );
}
