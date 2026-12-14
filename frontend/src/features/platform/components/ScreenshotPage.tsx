import { useEffect, type ReactNode } from 'react';

interface ScreenshotPageProps {
  src: string;
  alt: string;
  children?: ReactNode;
}

/**
 * Renders a source screenshot at native aspect ratio (1672:941), full-bleed in
 * the viewport, with a slot for absolutely-positioned hotspot overlays on top.
 * This guarantees the visible result is pixel-identical to the design file.
 */
export function ScreenshotPage({ src, alt, children }: ScreenshotPageProps) {
  useEffect(() => { document.title = alt + ' | Preview' }, [alt])
  return (
    <div className="flex h-dvh w-full items-center justify-center overflow-hidden bg-[#fdf3ee]">
      <div className="relative" style={{ width: 'min(100vw, calc(100dvh * 1672 / 941))', aspectRatio: '1672 / 941' }}>
        <img src={src} alt={alt} className="h-full w-full select-none object-contain" draggable={false} />
        {children}
        <span style={{ position: 'fixed', bottom: 4, right: 6, pointerEvents: 'none', background: '#133840', color: 'white', padding: '3px 9px', fontSize: 12, borderRadius: 8 }}>Preview · Sample data</span>
      </div>
    </div>
  );
}
