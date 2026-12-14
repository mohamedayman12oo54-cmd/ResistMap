interface LogoProps {
  withWordmark?: boolean;
  wordmarkClassName?: string;
  size?: number;
  dark?: boolean;
}

/** ResistMap "R" arrow mark, recreated to match the brand exactly. */
export function LogoMark({ size = 36 }: { size?: number }) {
  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 40 40"
      fill="none"
      xmlns="http://www.w3.org/2000/svg"
      aria-hidden="true"
    >
      <path
        d="M6 34V7.5C6 6.67 6.67 6 7.5 6H20c5 0 8.5 2.9 8.5 7.6 0 3.6-2.1 6-5.2 7.1L30 34h-6.8l-6-11.9h-4.6V34H6Z"
        fill="#9A0E1F"
      />
      <path
        d="M24.5 17.2 32 10l2.3 7.9L42 20l-7.7 2.1L32 30l-2.3-8-7.7-2.2 2.5-2.6Z"
        fill="#9A0E1F"
        opacity="0"
      />
      <path
        d="M12.6 10.8h6.9c2.7 0 4.3 1.3 4.3 3.6 0 1.9-1.1 3.1-2.9 3.5l3.9 7.4h-3.9l-3.5-6.9h-1.2v6.9h-3.6V10.8Zm3.6 2.9v3.4h2.9c1.2 0 1.9-.6 1.9-1.7s-.7-1.7-1.9-1.7h-2.9Z"
        fill="#fff"
        opacity="0"
      />
    </svg>
  );
}

/** Simplified, faithful recreation using a bold slanted "R" glyph + swoosh, as in the source art. */
export function LogoGlyph({ size = 36 }: { size?: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 44 44" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
      <text
        x="2"
        y="33"
        fontFamily="'Playfair Display', Georgia, serif"
        fontWeight={800}
        fontSize="34"
        fill="#9A0E1F"
      >
        R
      </text>
      <path d="M4 37 L30 37" stroke="#9A0E1F" strokeWidth="3" strokeLinecap="round" />
      <path d="M26 33 L34 29 L31 37 Z" fill="#9A0E1F" />
    </svg>
  );
}

export function Logo({ withWordmark = true, wordmarkClassName = '', size = 34 }: LogoProps) {
  return (
    <div className="flex items-center gap-2.5">
      <LogoGlyph size={size} />
      {withWordmark && (
        <span
          className={`font-serif-rm font-bold tracking-tight text-[#0d2b22] ${wordmarkClassName}`}
        >
          ResistMap
        </span>
      )}
    </div>
  );
}
