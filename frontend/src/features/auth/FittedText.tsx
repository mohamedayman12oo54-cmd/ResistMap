import type { ReactNode } from 'react'
/** A line of text that is fitted to the exact width it has in the reference. */
export const Fit = ({ w, children }: { w: number; children: ReactNode }) => <span className="fit" data-w={w}>{children}</span>


