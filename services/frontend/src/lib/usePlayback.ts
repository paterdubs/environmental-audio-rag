import { useCallback, useEffect, useRef, useState } from "react";

export interface SeekOptions {
  play?: boolean;
  /** Pause automatically when playback reaches this time ("play this event"). */
  until?: number | null;
}

export interface Playback {
  /** Callback ref: listeners attach to the element itself, so they exist even when the
   *  <audio> mounts after the first render (the old effect-on-mount missed that case). */
  ref: (element: HTMLAudioElement | null) => void;
  time: number;
  duration: number;
  playing: boolean;
  ready: boolean;
  seek: (seconds: number, options?: SeekOptions) => void;
  toggle: () => void;
}

export function usePlayback(): Playback {
  const [element, setElement] = useState<HTMLAudioElement | null>(null);
  const [time, setTime] = useState(0);
  const [duration, setDuration] = useState(0);
  const [playing, setPlaying] = useState(false);
  const [ready, setReady] = useState(false);
  const stopAt = useRef<number | null>(null);

  useEffect(() => {
    if (!element) return;
    let frame = 0;
    const tick = () => {
      if (stopAt.current !== null && element.currentTime >= stopAt.current) {
        stopAt.current = null;
        element.pause();
      }
      setTime(element.currentTime);
      if (!element.paused) frame = requestAnimationFrame(tick);
    };
    const onPlay = () => {
      setPlaying(true);
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(tick);
    };
    const onPause = () => {
      setPlaying(false);
      setTime(element.currentTime);
    };
    const onSeeked = () => setTime(element.currentTime);
    const onReady = () => {
      setReady(true);
      setDuration(Number.isFinite(element.duration) ? element.duration : 0);
      setTime(element.currentTime);
    };
    const events: [string, () => void][] = [
      ["play", onPlay], ["pause", onPause], ["ended", onPause], ["seeked", onSeeked], ["loadedmetadata", onReady],
    ];
    events.forEach(([name, handler]) => element.addEventListener(name, handler));
    if (element.readyState >= 1) onReady();
    return () => {
      cancelAnimationFrame(frame);
      events.forEach(([name, handler]) => element.removeEventListener(name, handler));
    };
  }, [element]);

  const seek = useCallback(
    (seconds: number, options: SeekOptions = {}) => {
      if (!element) return;
      element.currentTime = Math.max(0, seconds);
      setTime(element.currentTime);
      stopAt.current = options.until ?? null;
      if (options.play) element.play().catch(() => setPlaying(false));
    },
    [element],
  );

  const toggle = useCallback(() => {
    if (!element) return;
    stopAt.current = null;
    if (element.paused) element.play().catch(() => setPlaying(false));
    else element.pause();
  }, [element]);

  return { ref: setElement, time, duration, playing, ready, seek, toggle };
}
