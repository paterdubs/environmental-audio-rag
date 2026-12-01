import { useQuery } from "@tanstack/react-query";

/** Peaks are computed in the browser at 8 kHz (≈19 MB Float32 for a 10-minute file). */
const DECODE_RATE = 8000;
export const PEAK_COUNT = 720;

/** Max-abs per bucket, normalised to the loudest bucket and gently compressed so quiet
 *  passages stay visible. Pure, so it is unit-tested without Web Audio. */
export function computePeaks(samples: Float32Array, buckets = PEAK_COUNT): number[] {
  if (samples.length === 0 || buckets <= 0) return [];
  const size = samples.length / buckets;
  const peaks = Array.from({ length: buckets }, (_, i) => {
    const start = Math.floor(i * size);
    const end = Math.max(start + 1, Math.floor((i + 1) * size));
    let peak = 0;
    for (let j = start; j < end && j < samples.length; j += 1) peak = Math.max(peak, Math.abs(samples[j]));
    return peak;
  });
  const loudest = Math.max(...peaks);
  return loudest > 0 ? peaks.map((p) => (p / loudest) ** 0.7) : peaks;
}

async function decodePeaks(url: string, signal: AbortSignal): Promise<number[]> {
  const response = await fetch(url, { signal });
  if (!response.ok) throw new Error(`audio ${response.status}`);
  const buffer = await response.arrayBuffer();
  const context = new OfflineAudioContext(1, 1, DECODE_RATE);
  const audio = await context.decodeAudioData(buffer);
  return computePeaks(audio.getChannelData(0));
}

/** Decorative waveform data; on any failure the view simply omits the waveform. */
export function useWaveform(url: string) {
  return useQuery({
    queryKey: ["waveform", url],
    queryFn: ({ signal }) => decodePeaks(url, signal),
    staleTime: Infinity,
    gcTime: 5 * 60_000,
    retry: false,
  });
}
