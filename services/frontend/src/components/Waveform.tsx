import { useId } from "react";

/** Mirrored peak envelope; the played part is drawn darker. Decorative (aria-hidden). */
export function Waveform({ peaks, progress }: { peaks: number[]; progress: number }) {
  const clip = useId();
  if (peaks.length === 0) return null;
  const n = peaks.length;
  const top = peaks.map((p, i) => `${i},${50 - Math.max(0.6, p * 48)}`);
  const bottom = peaks.map((p, i) => `${i},${50 + Math.max(0.6, p * 48)}`).reverse();
  const d = `M0,50 L${top.join(" L")} L${n - 1},50 L${bottom.join(" L")} Z`;
  return (
    <svg className="waveform" viewBox={`0 0 ${n - 1} 100`} preserveAspectRatio="none" aria-hidden="true" focusable="false">
      <defs>
        <clipPath id={clip}>
          <rect x="0" y="0" width={Math.max(0, Math.min(1, progress)) * (n - 1)} height="100" />
        </clipPath>
      </defs>
      <path d={d} className="waveform-rest" />
      <path d={d} className="waveform-played" clipPath={`url(#${clip})`} />
    </svg>
  );
}
