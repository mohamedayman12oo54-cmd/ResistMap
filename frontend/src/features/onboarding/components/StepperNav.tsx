import { ONBOARDING_STEPS } from '../data/steps';
import { NAV_ICONS, CheckIcon } from './StepIcons';

interface StepperNavProps {
  currentIndex: number;
  onStepClick: (index: number) => void;
}

export function StepperNav({ currentIndex, onStepClick }: StepperNavProps) {
  return (
    <div className="flex items-start justify-between px-2 sm:px-6">
      {ONBOARDING_STEPS.map((step, i) => {
        const Icon = NAV_ICONS[i];
        const isActive = step.index === currentIndex;
        const isDone = step.index < currentIndex;
        const isLast = i === ONBOARDING_STEPS.length - 1;

        return (
          <div key={step.id} className="flex flex-1 items-start">
            <button
              type="button"
              onClick={() => onStepClick(step.index)}
              className="flex flex-col items-center gap-2 outline-none"
            >
              <span
                className={[
                  'flex h-12 w-12 items-center justify-center rounded-full border-2 transition-all',
                  isActive
                    ? 'border-[var(--rm-maroon)] bg-[var(--rm-maroon)] text-white shadow-[0_0_0_6px_rgba(142,14,31,0.12)]'
                    : isDone
                      ? 'border-[var(--rm-green)] bg-[var(--rm-green)] text-white'
                      : 'border-[#e6c9c1] bg-white text-[#c9a8a0]',
                ].join(' ')}
              >
                {isDone ? <CheckIcon className="h-5 w-5" /> : <Icon className="h-5 w-5" />}
              </span>
              <span
                className={[
                  'text-[13px] font-semibold',
                  isActive ? 'text-[var(--rm-maroon)]' : isDone ? 'text-[var(--rm-green)]' : 'text-[#b99d96]',
                ].join(' ')}
              >
                {step.navLabel}
              </span>
            </button>
            {!isLast && (
              <div className="mt-6 h-[2px] flex-1 bg-gradient-to-r from-[#e6c9c1] to-[#e6c9c1]" />
            )}
          </div>
        );
      })}
    </div>
  );
}
