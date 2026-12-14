import type { ReactNode } from 'react'
export default function SectionIntro({ eyebrow, icon, title, children, id }: { eyebrow: string; icon?: ReactNode; title: string; children: ReactNode; id?: string }) {
  return <header className="pf-intro"><p className="pf-eyebrow">{icon ?? <i aria-hidden />}{eyebrow}</p><h2 id={id}>{title}</h2><p className="pf-sub">{children}</p></header>
}
