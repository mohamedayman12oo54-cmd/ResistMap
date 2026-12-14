import type { CSSProperties } from 'react';

/**
 * The design reference canvas is 1672 x 941 (the exported screenshots).
 * All hotspot coordinates below are measured directly against that canvas,
 * then expressed as percentages so they land correctly at any render size,
 * since the parent keeps the exact 1672:941 aspect ratio.
 */
export const CANVAS_W = 1672;
export const CANVAS_H = 941;

export interface Rect {
  left: number;
  top: number;
  width: number;
  height: number;
}

export function pct(rect: Rect): CSSProperties {
  return {
    position: 'absolute',
    left: `${(rect.left / CANVAS_W) * 100}%`,
    top: `${(rect.top / CANVAS_H) * 100}%`,
    width: `${(rect.width / CANVAS_W) * 100}%`,
    height: `${(rect.height / CANVAS_H) * 100}%`,
  };
}
