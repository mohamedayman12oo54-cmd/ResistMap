import { useEffect, useLayoutEffect, type CSSProperties, useCallback, type RefObject } from 'react'

/** Position and size on the 1672 x 941 reference (used by desktop layouts only). */
export const at = (x: number, y: number, w?: number, h?: number) =>
  ({ '--x': x, '--y': y, '--w': w ?? 'initial', '--h': h ?? 'initial' }) as CSSProperties

/** Keeps every `Fit` line the same width as the reference, whatever font actually loads. */
export function useFit(root: RefObject<HTMLElement | null>) {
  const fit = useCallback(() => {
    const desktop = window.matchMedia('(min-width:1024px)').matches
    const s = Math.min(window.innerWidth / 1672, window.innerHeight / 941)
    root.current?.querySelectorAll<HTMLElement>('.fit').forEach((el) => {
      el.style.transform = ''
      if (desktop && el.offsetWidth) el.style.transform = `scaleX(${(Number(el.dataset.w) * s) / el.offsetWidth})`
    })
  }, [root])
  useLayoutEffect(fit)
  useEffect(() => {
    document.fonts?.ready.then(fit)
    document.fonts?.addEventListener('loadingdone', fit)
    window.addEventListener('resize', fit)
    return () => { window.removeEventListener('resize', fit); document.fonts?.removeEventListener('loadingdone', fit) }
  }, [fit])
}

