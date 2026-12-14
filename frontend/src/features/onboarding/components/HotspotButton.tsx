import type { ReactNode } from 'react'
import { pct, type Rect } from './geometry'

interface HotspotProps extends Rect {
  onClick?: () => void;
  label: string;
  disabled?: boolean;
  shape?: 'rect' | 'circle';
  children?: ReactNode;
}

export function Hotspot({ onClick, label, disabled, shape = 'rect', children, ...rect }: HotspotProps) {
  return (
    <button
      type="button"
      aria-label={label}
      title={label}
      disabled={disabled}
      onClick={onClick}
      style={pct(rect)}
      className={[
        'focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-teal-700',
        disabled ? 'cursor-default' : 'cursor-pointer',
        shape === 'circle' ? 'rounded-full' : 'rounded-xl',
      ].join(' ')}
    >
      {children}
    </button>
  );
}
