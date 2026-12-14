import type { CSSProperties } from 'react'
/** Values are pixels on the 1586 x 992 reference; CSS multiplies them by --u. */
export const v = (o: { x?: number; y?: number; f?: number }) =>
  Object.fromEntries(Object.entries(o).map(([k, n]) => [`--${k}`, n])) as CSSProperties
