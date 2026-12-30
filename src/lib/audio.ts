// Subtle synthesized medical-monitor audio cues (zero external MP3 bloat)
let audioCtx: AudioContext | null = null;

function getCtx(): AudioContext | null {
  if (typeof window === 'undefined') return null;
  const Ctx = window.AudioContext || (window as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext;
  if (!Ctx) return null;
  if (!audioCtx) audioCtx = new Ctx();
  if (audioCtx.state === 'suspended') {
    audioCtx.resume().catch(() => {});
  }
  return audioCtx;
}

function beep(freq: number, duration: number, type: OscillatorType = 'sine', gainVal = 0.06, delay = 0) {
  const ctx = getCtx();
  if (!ctx) return;
  const now = ctx.currentTime + delay;
  const osc = ctx.createOscillator();
  const gain = ctx.createGain();
  osc.type = type;
  osc.frequency.setValueAtTime(freq, now);
  gain.gain.setValueAtTime(0.0001, now);
  gain.gain.exponentialRampToValueAtTime(gainVal, now + 0.015);
  gain.gain.exponentialRampToValueAtTime(0.0001, now + duration);
  osc.connect(gain);
  gain.connect(ctx.destination);
  osc.start(now);
  osc.stop(now + duration + 0.02);
}

export function playSfx(
  kind: 'correct' | 'wrong' | 'flip' | 'pager' | 'clear' | 'tap',
  enabled: boolean,
  haptics = true
) {
  if (haptics && typeof navigator !== 'undefined' && 'vibrate' in navigator) {
    try {
      if (kind === 'correct') navigator.vibrate(20);
      else if (kind === 'wrong') navigator.vibrate([45, 35, 45]);
      else if (kind === 'pager') navigator.vibrate([70, 50, 70, 50, 90]);
      else if (kind === 'clear') navigator.vibrate([30, 40, 30, 40, 80]);
    } catch {
      // ignore haptic denial
    }
  }
  if (!enabled) return;
  if (kind === 'tap') {
    beep(680, 0.045, 'sine', 0.025);
  } else if (kind === 'flip') {
    beep(520, 0.06, 'triangle', 0.03);
  } else if (kind === 'correct') {
    beep(784, 0.09, 'sine', 0.055, 0);
    beep(1046, 0.14, 'sine', 0.05, 0.08);
  } else if (kind === 'wrong') {
    beep(240, 0.14, 'sawtooth', 0.045, 0);
    beep(195, 0.18, 'sawtooth', 0.04, 0.12);
  } else if (kind === 'pager') {
    beep(980, 0.08, 'square', 0.03, 0);
    beep(980, 0.08, 'square', 0.03, 0.14);
    beep(1180, 0.12, 'square', 0.03, 0.28);
  } else if (kind === 'clear') {
    beep(523, 0.1, 'triangle', 0.055, 0);
    beep(659, 0.1, 'triangle', 0.055, 0.09);
    beep(784, 0.12, 'triangle', 0.055, 0.18);
    beep(1046, 0.24, 'triangle', 0.06, 0.28);
  }
}
