interface ProgressDotsProps {
  total: number;
  current: number;
}

export function ProgressDots({ total, current }: ProgressDotsProps) {
  return (
    <div className="flex items-center gap-2.5">
      {Array.from({ length: total }).map((_, i) => (
        <span
          key={i}
          className={[
            'h-2.5 rounded-full transition-all',
            i + 1 === current ? 'w-6 bg-[var(--rm-maroon)]' : 'w-2.5 bg-[#ecd3cc]',
          ].join(' ')}
        />
      ))}
    </div>
  );
}
