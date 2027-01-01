import { useEffect, useMemo, useState } from 'react';
import {
  ArrowDown,
  ArrowUp,
  CheckCircle2,
  XCircle,
  RotateCcw,
  BookOpen,
  ShieldCheck,
  AlertTriangle,
  Crosshair,
  Eye,
  Layers,
  FlaskConical,
  ListOrdered,
  Wrench,
  Stethoscope,
  PlayCircle,
  HelpCircle,
  Sparkles,
} from 'lucide-react';
import type { DrillItem, SourceRef } from '@/types/schema';
import { formatInlineMarkdown, findMatchingAbbreviations } from '@/lib/format';
import { useGameStore } from '@/store/useGameStore';
import { MediaViewer } from './MediaViewer';
import { playSfx } from '@/lib/audio';
import { gradeVivaWithGemini, type VivaGradeResult } from '@/lib/gemini';
import { getApiKey } from '@/lib/storage';

interface DrillRendererProps {
  drill: DrillItem;
  onAnswered: (ok: boolean) => void;
  onNext?: () => void;
  nextLabel?: string;
  showSources?: boolean;
  keyPrefix?: string;
}

function deterministicShuffle<T>(items: T[], seedStr: string): T[] {
  const arr = [...items];
  let seed = 0;
  for (let i = 0; i < seedStr.length; i++) {
    seed = (seed * 31 + seedStr.charCodeAt(i)) >>> 0;
  }
  const rand = () => {
    seed = (seed * 1664525 + 1013904223) >>> 0;
    return seed / 4294967296;
  };
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(rand() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  // Ensure sequence doesn't accidentally stay identical to correct order if len >= 2
  if (arr.length >= 2 && arr.every((v, i) => v === items[i])) {
    [arr[0], arr[1]] = [arr[1], arr[0]];
  }
  return arr;
}

const DRILL_META: Record<DrillItem['type'], { label: string; color: string; icon: React.ReactNode }> = {
  mcq: { label: 'MCQ', color: 'text-sky-400 bg-sky-500/15 border-sky-500/30', icon: <HelpCircle className="w-3.5 h-3.5" /> },
  flashcard: { label: 'FLASHCARD', color: 'text-purple-400 bg-purple-500/15 border-purple-500/30', icon: <Layers className="w-3.5 h-3.5" /> },
  sequence: { label: 'SEQUENCE ORDER', color: 'text-amber-400 bg-amber-500/15 border-amber-500/30', icon: <ListOrdered className="w-3.5 h-3.5" /> },
  loadout: { label: 'TRAY LOADOUT', color: 'text-emerald-400 bg-emerald-500/15 border-emerald-500/30', icon: <Wrench className="w-3.5 h-3.5" /> },
  spotter: { label: 'IMAGE SPOTTER', color: 'text-rose-400 bg-rose-500/15 border-rose-500/30', icon: <Crosshair className="w-3.5 h-3.5" /> },
  viva: { label: 'VIVA / OSCE', color: 'text-cyan-400 bg-cyan-500/15 border-cyan-500/30', icon: <Stethoscope className="w-3.5 h-3.5" /> },
  lab_interp: { label: 'LAB / ABG INTERP', color: 'text-indigo-400 bg-indigo-500/15 border-indigo-500/30', icon: <FlaskConical className="w-3.5 h-3.5" /> },
  video_checkpoint: { label: 'VIDEO CHECKPOINT', color: 'text-orange-400 bg-orange-500/15 border-orange-500/30', icon: <PlayCircle className="w-3.5 h-3.5" /> },
};

function SourcesStrip({ sources }: { sources?: SourceRef[] }) {
  if (!sources?.length) return null;
  return (
    <div className="flex flex-wrap gap-1.5 pt-2 border-t border-[var(--border)]">
      {sources.map((s, idx) => (
        <span
          key={idx}
          className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[11px] border ${
            s.verified
              ? 'bg-emerald-500/10 text-emerald-500 dark:text-emerald-300 border-emerald-500/30'
              : 'bg-amber-500/10 text-amber-600 dark:text-amber-300 border-amber-500/30'
          }`}
        >
          {s.verified ? <ShieldCheck className="w-3 h-3" /> : <AlertTriangle className="w-3 h-3" />}
          {s.citation}
        </span>
      ))}
    </div>
  );
}

export function DrillRenderer({
  drill,
  onAnswered,
  onNext,
  nextLabel = 'Next Question →',
  showSources = true,
  keyPrefix = '',
}: DrillRendererProps) {
  const abbrs = useGameStore((s) => s.abbreviations);
  const openLegend = useGameStore((s) => s.openLegend);
  const soundEnabled = useGameStore((s) => s.state.settings.soundEnabled);
  const hapticsEnabled = useGameStore((s) => s.state.settings.hapticsEnabled);
  const meta = DRILL_META[drill.type];

  // Shared result state (reset per drill id)
  const [answered, setAnswered] = useState(false);
  const [wasCorrect, setWasCorrect] = useState<boolean | null>(null);

  // MCQ / Spotter / Video Checkpoint state
  const [pickedIdx, setPickedIdx] = useState<number | null>(null);
  const [hotspotClick, setHotspotClick] = useState<{ x: number; y: number; hit: boolean } | null>(null);

  // Flashcard state
  const [flipped, setFlipped] = useState(false);

  // Sequence state
  const initialSeq = useMemo(
    () => (drill.type === 'sequence' ? deterministicShuffle(drill.orderedItems, `${keyPrefix}${drill.id}`) : []),
    [drill, keyPrefix]
  );
  const [seqOrder, setSeqOrder] = useState<string[]>(initialSeq);

  // Loadout & Lab state
  const [slotPicks, setSlotPicks] = useState<Record<string, string>>({});

  // Viva state
  const [vivaStageIdx, setVivaStageIdx] = useState(0);
  const [vivaRevealed, setVivaRevealed] = useState<Record<number, boolean>>({});
  const [vivaChecks, setVivaChecks] = useState<Record<string, boolean>>({});
  const [vivaDraft, setVivaDraft] = useState('');
  const [vivaAiBusy, setVivaAiBusy] = useState(false);
  const [vivaAiErr, setVivaAiErr] = useState<string | null>(null);
  const [vivaAiRes, setVivaAiRes] = useState<VivaGradeResult | null>(null);
  const setTab = useGameStore((s) => s.setTab);
  const geminiModel = useGameStore((s) => s.state.settings.geminiModel);

  useEffect(() => {
    setAnswered(false);
    setWasCorrect(null);
    setPickedIdx(null);
    setHotspotClick(null);
    setFlipped(false);
    setSeqOrder(drill.type === 'sequence' ? deterministicShuffle(drill.orderedItems, `${keyPrefix}${drill.id}`) : []);
    setSlotPicks({});
    setVivaStageIdx(0);
    setVivaRevealed({});
    setVivaChecks({});
    setVivaDraft('');
    setVivaAiBusy(false);
    setVivaAiErr(null);
    setVivaAiRes(null);
  }, [drill.id, drill.type, keyPrefix]);

  // Extract abbreviations present in this drill for one-tap Legend
  const drillText = useMemo(() => {
    if (drill.type === 'mcq') return `${drill.prompt} ${drill.options.join(' ')}`;
    if (drill.type === 'flashcard') return `${drill.front} ${drill.back}`;
    if (drill.type === 'sequence') return `${drill.prompt} ${drill.orderedItems.join(' ')}`;
    if (drill.type === 'loadout') return `${drill.scenario} ${drill.slots.map((s) => `${s.label} ${s.options.join(' ')}`).join(' ')}`;
    if (drill.type === 'spotter') return `${drill.prompt} ${drill.findingTitle}`;
    if (drill.type === 'viva') return `${drill.title} ${drill.openingStem}`;
    if (drill.type === 'lab_interp') return `${drill.title} ${drill.vignette} ${drill.values.map((v) => v.label).join(' ')}`;
    return `${drill.title} ${drill.prompt}`;
  }, [drill]);
  const matchedAbbrs = useMemo(() => findMatchingAbbreviations(drillText, abbrs), [drillText, abbrs]);

  const finish = (ok: boolean) => {
    setAnswered(true);
    setWasCorrect(ok);
    onAnswered(ok);
  };

  // Sequence helpers
  const moveSeqItem = (idx: number, dir: -1 | 1) => {
    if (answered) return;
    const target = idx + dir;
    if (target < 0 || target >= seqOrder.length) return;
    const next = [...seqOrder];
    [next[idx], next[target]] = [next[target], next[idx]];
    setSeqOrder(next);
    playSfx('tap', soundEnabled, hapticsEnabled);
  };

  const legendOpen = useGameStore((s) => s.legendOpen);
  const rankModalOpen = useGameStore((s) => s.rankModalOpen);

  // Keyboard shortcuts for MCQ/Spotter (1-4 or A-D)
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (legendOpen || rankModalOpen) return;
      if (e.ctrlKey || e.metaKey || e.altKey) return;
      const tgt = e.target as HTMLElement | null;
      if (tgt && (tgt.tagName === 'INPUT' || tgt.tagName === 'TEXTAREA' || tgt.tagName === 'SELECT' || tgt.isContentEditable)) {
        return;
      }
      if (answered) {
        if (e.key === 'Enter' && onNext) onNext();
        return;
      }
      if (drill.type === 'mcq' || drill.type === 'spotter' || drill.type === 'video_checkpoint') {
        const keyMap: Record<string, number> = { a: 0, b: 1, c: 2, d: 3, '1': 0, '2': 1, '3': 2, '4': 3 };
        const idx = keyMap[e.key.toLowerCase()];
        if (typeof idx === 'number' && idx < drill.options.length) {
          setPickedIdx(idx);
          finish(idx === drill.answerIndex);
        }
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [answered, drill, onNext, legendOpen, rankModalOpen]);

  return (
    <div className="card-surface rounded-2xl p-4 sm:p-5 space-y-4 pop-in">
      {/* Top badge bar */}
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div className="flex items-center gap-2 flex-wrap">
          <span className={`inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-[11px] font-bold border ${meta.color}`}>
            {meta.icon}
            {meta.label}
          </span>
          {drill.origin === 'new' && (
            <span className="px-2 py-0.5 rounded-full text-[10px] font-bold bg-emerald-500/15 text-emerald-400 border border-emerald-500/30">
              NEW
            </span>
          )}
          {drill.origin === 'legacy' && (
            <span className="px-2 py-0.5 rounded-full text-[10px] font-semibold bg-[var(--bg-subtle)] text-[var(--text-muted)] border border-[var(--border)]">
              CLASSIC JR1
            </span>
          )}
          {drill.type === 'spotter' && (
            <span className="px-2 py-0.5 rounded-full text-[10px] font-semibold bg-[var(--bg-subtle)] text-[var(--text-muted)] border border-[var(--border)]">
              {drill.category}
            </span>
          )}
        </div>
        {matchedAbbrs.length > 0 && (
          <button
            type="button"
            onClick={() => openLegend(matchedAbbrs[0].term)}
            className="inline-flex items-center gap-1 text-[11px] font-semibold text-[var(--accent)] hover:underline"
          >
            <BookOpen className="w-3.5 h-3.5" />
            Legend ({matchedAbbrs.length})
          </button>
        )}
      </div>

      {/* ============= 1. MCQ ============= */}
      {drill.type === 'mcq' && (
        <div className="space-y-3">
          <p className="text-[15px] sm:text-base font-semibold leading-relaxed" dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(drill.prompt) }} />
          {drill.media && <MediaViewer media={drill.media} />}
          <div className="space-y-2">
            {drill.options.map((opt, idx) => {
              const isCorrect = idx === drill.answerIndex;
              const isPicked = idx === pickedIdx;
              let cls = 'bg-[var(--bg-subtle)] border-[var(--border)] hover:border-[var(--accent)]';
              if (answered) {
                if (isCorrect) cls = 'bg-emerald-500/15 border-emerald-500 text-emerald-700 dark:text-emerald-200';
                else if (isPicked) cls = 'bg-rose-500/15 border-rose-500 text-rose-700 dark:text-rose-200';
                else cls = 'bg-[var(--bg-subtle)] border-[var(--border)] opacity-60';
              }
              return (
                <button
                  key={idx}
                  type="button"
                  disabled={answered}
                  onClick={() => {
                    setPickedIdx(idx);
                    finish(idx === drill.answerIndex);
                  }}
                  className={`w-full text-left p-3 rounded-xl border transition-all flex items-start gap-3 ${cls}`}
                >
                  <span className="w-6 h-6 rounded-lg bg-black/10 dark:bg-white/10 font-mono text-xs font-bold flex items-center justify-center shrink-0 mt-0.5">
                    {String.fromCharCode(65 + idx)}
                  </span>
                  <span className="text-sm leading-snug flex-1" dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(opt) }} />
                  {answered && isCorrect && <CheckCircle2 className="w-5 h-5 text-emerald-500 shrink-0" />}
                  {answered && isPicked && !isCorrect && <XCircle className="w-5 h-5 text-rose-500 shrink-0" />}
                </button>
              );
            })}
          </div>
          {answered && drill.rationale && (
            <div className={`p-3 rounded-xl border text-sm leading-relaxed ${wasCorrect ? 'bg-emerald-500/10 border-emerald-500/30' : 'bg-rose-500/10 border-rose-500/30'}`}>
              <strong className="block mb-1">{wasCorrect ? '✓ Spot on!' : '✗ Clinical Rationale:'}</strong>
              <span dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(drill.rationale) }} />
            </div>
          )}
        </div>
      )}

      {/* ============= 2. FLASHCARD (True 3D Flip) ============= */}
      {drill.type === 'flashcard' && (
        <div className="space-y-3">
          {drill.media && <MediaViewer media={drill.media} />}
          <div className="flip-stage">
            <div
              onClick={() => {
                setFlipped((f) => !f);
                playSfx('flip', soundEnabled, hapticsEnabled);
              }}
              className={`flip-inner min-h-[170px] cursor-pointer ${flipped ? 'is-flipped' : ''}`}
            >
              <div className="flip-face min-h-[170px] rounded-2xl border-2 border-[var(--border)] bg-[var(--bg-subtle)] p-5 flex flex-col justify-center items-center text-center">
                <span className="text-[10px] font-bold uppercase tracking-widest text-[var(--accent)] mb-2">
                  PROMPT · Tap to flip
                </span>
                <div className="text-base font-bold leading-relaxed" dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(drill.front) }} />
              </div>
              <div className="flip-face flip-back min-h-[170px] rounded-2xl border-2 border-emerald-500/40 bg-emerald-500/10 p-5 flex flex-col justify-center items-center text-center">
                <span className="text-[10px] font-bold uppercase tracking-widest text-emerald-500 mb-2">
                  ANSWER
                </span>
                <div className="text-sm sm:text-[15px] leading-relaxed" dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(drill.back) }} />
              </div>
            </div>
          </div>
          {!flipped ? (
            <button
              type="button"
              onClick={() => {
                setFlipped(true);
                playSfx('flip', soundEnabled, hapticsEnabled);
              }}
              className="w-full py-2.5 rounded-xl bg-[var(--accent)] text-white dark:text-slate-950 font-bold text-sm hover:opacity-90"
            >
              Flip Card
            </button>
          ) : !answered ? (
            <div className="grid grid-cols-2 gap-2.5">
              <button
                type="button"
                onClick={() => finish(false)}
                className="py-2.5 rounded-xl bg-rose-500/15 hover:bg-rose-500/25 text-rose-500 dark:text-rose-300 border border-rose-500/40 font-bold text-sm"
              >
                Missed (Red-Tag)
              </button>
              <button
                type="button"
                onClick={() => finish(true)}
                className="py-2.5 rounded-xl bg-emerald-500/15 hover:bg-emerald-500/25 text-emerald-600 dark:text-emerald-300 border border-emerald-500/40 font-bold text-sm"
              >
                Got It ✓
              </button>
            </div>
          ) : null}
        </div>
      )}

      {/* ============= 3. SEQUENCE (Interactive Step Ordering) ============= */}
      {drill.type === 'sequence' && (
        <div className="space-y-3">
          <p className="text-[15px] font-semibold leading-snug" dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(drill.prompt) }} />
          <p className="text-xs text-[var(--text-muted)]">
            Arrange the steps in exact safe clinical order using the up/down arrows, then submit.
          </p>
          <div className="space-y-2">
            {seqOrder.map((step, idx) => {
              const exactMatch = answered && step === drill.orderedItems[idx];
              const wrongPos = answered && !exactMatch;
              return (
                <div
                  key={`${step}-${idx}`}
                  className={`flex items-center gap-2 p-2.5 rounded-xl border transition-all ${
                    exactMatch
                      ? 'bg-emerald-500/15 border-emerald-500'
                      : wrongPos
                      ? 'bg-rose-500/15 border-rose-500'
                      : 'bg-[var(--bg-subtle)] border-[var(--border)]'
                  }`}
                >
                  <span className="w-6 h-6 rounded-lg bg-[var(--accent-soft)] text-[var(--accent)] font-mono text-xs font-extrabold flex items-center justify-center shrink-0">
                    {idx + 1}
                  </span>
                  <span className="text-sm flex-1 leading-snug">{step}</span>
                  {!answered ? (
                    <div className="flex items-center gap-1 shrink-0">
                      <button
                        type="button"
                        disabled={idx === 0}
                        onClick={() => moveSeqItem(idx, -1)}
                        className="p-1.5 rounded-lg bg-black/10 dark:bg-white/10 hover:bg-[var(--accent-soft)] disabled:opacity-30"
                        aria-label="Move up"
                      >
                        <ArrowUp className="w-3.5 h-3.5" />
                      </button>
                      <button
                        type="button"
                        disabled={idx === seqOrder.length - 1}
                        onClick={() => moveSeqItem(idx, 1)}
                        className="p-1.5 rounded-lg bg-black/10 dark:bg-white/10 hover:bg-[var(--accent-soft)] disabled:opacity-30"
                        aria-label="Move down"
                      >
                        <ArrowDown className="w-3.5 h-3.5" />
                      </button>
                    </div>
                  ) : exactMatch ? (
                    <CheckCircle2 className="w-4 h-4 text-emerald-500 shrink-0" />
                  ) : (
                    <XCircle className="w-4 h-4 text-rose-500 shrink-0" />
                  )}
                </div>
              );
            })}
          </div>
          {!answered ? (
            <div className="flex gap-2">
              <button
                type="button"
                onClick={() => setSeqOrder(deterministicShuffle(drill.orderedItems, `${drill.id}-${Date.now()}`))}
                className="px-3 py-2.5 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] text-sm font-semibold inline-flex items-center gap-1.5"
              >
                <RotateCcw className="w-4 h-4" /> Shuffle
              </button>
              <button
                type="button"
                onClick={() => {
                  const ok = seqOrder.every((s, i) => s === drill.orderedItems[i]);
                  finish(ok);
                }}
                className="flex-1 py-2.5 rounded-xl bg-[var(--accent)] text-white dark:text-slate-950 font-bold text-sm"
              >
                Check Order
              </button>
            </div>
          ) : (
            <div className={`p-3 rounded-xl border text-sm ${wasCorrect ? 'bg-emerald-500/10 border-emerald-500/30' : 'bg-rose-500/10 border-rose-500/30'}`}>
              <strong className="block mb-1">{wasCorrect ? '✓ Exact sequence mastered!' : '✗ Correct Order:'}</strong>
              {!wasCorrect && (
                <ol className="list-decimal pl-5 space-y-0.5 text-xs">
                  {drill.orderedItems.map((it, i) => (
                    <li key={i} dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(it) }} />
                  ))}
                </ol>
              )}
              {drill.rationale && (
                <p className="mt-1.5 text-xs opacity-90" dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(drill.rationale) }} />
              )}
            </div>
          )}
        </div>
      )}

      {/* ============= 4. LOADOUT (Interactive Instrument / Setup Tray Builder) ============= */}
      {drill.type === 'loadout' && (
        <div className="space-y-3">
          <div className="p-3 rounded-xl bg-[var(--accent-soft)] border border-[var(--accent)]/30 text-sm font-semibold">
            {drill.scenario}
          </div>
          <div className="space-y-3">
            {drill.slots.map((slot) => {
              const selected = slotPicks[slot.key];
              const correctVal = drill.answerMap[slot.key];
              return (
                <div key={slot.key} className="space-y-1.5">
                  <div className="text-xs font-bold uppercase tracking-wider text-[var(--text-muted)] flex items-center justify-between">
                    <span>{slot.label}</span>
                    {answered && (
                      <span className={selected === correctVal ? 'text-emerald-500' : 'text-rose-500'}>
                        {selected === correctVal ? '✓ Match' : `Need: ${correctVal}`}
                      </span>
                    )}
                  </div>
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-1.5">
                    {slot.options.map((opt) => {
                      const isSel = selected === opt;
                      const isRight = opt === correctVal;
                      let cls = 'bg-[var(--bg-subtle)] border-[var(--border)] hover:border-[var(--accent)]';
                      if (!answered && isSel) cls = 'bg-[var(--accent-soft)] border-[var(--accent)] ring-1 ring-[var(--accent)] font-semibold';
                      if (answered) {
                        if (isRight) cls = 'bg-emerald-500/15 border-emerald-500 font-semibold';
                        else if (isSel) cls = 'bg-rose-500/15 border-rose-500';
                        else cls = 'bg-[var(--bg-subtle)] border-[var(--border)] opacity-55';
                      }
                      return (
                        <button
                          key={opt}
                          type="button"
                          disabled={answered}
                          onClick={() => {
                            setSlotPicks((p) => ({ ...p, [slot.key]: opt }));
                            playSfx('tap', soundEnabled, hapticsEnabled);
                          }}
                          className={`p-2.5 rounded-xl border text-left text-xs sm:text-sm transition-all ${cls}`}
                        >
                          <span dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(opt) }} />
                        </button>
                      );
                    })}
                  </div>
                </div>
              );
            })}
          </div>
          {!answered ? (
            <button
              type="button"
              disabled={Object.keys(slotPicks).length < drill.slots.length}
              onClick={() => {
                const ok = drill.slots.every((s) => slotPicks[s.key] === drill.answerMap[s.key]);
                finish(ok);
              }}
              className="w-full py-2.5 rounded-xl bg-[var(--accent)] text-white dark:text-slate-950 font-bold text-sm disabled:opacity-40"
            >
              Lock Tray Setup ({Object.keys(slotPicks).length}/{drill.slots.length} selected)
            </button>
          ) : (
            <div className={`p-3 rounded-xl border text-sm ${wasCorrect ? 'bg-emerald-500/10 border-emerald-500/30' : 'bg-rose-500/10 border-rose-500/30'}`}>
              <strong className="block mb-1">{wasCorrect ? '✓ Ready for bedside! Tray complete.' : '✗ Check tray slots highlighted above.'}</strong>
              {drill.rationale && <span dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(drill.rationale) }} />}
            </div>
          )}
        </div>
      )}

      {/* ============= 5. IMAGE SPOTTER (Zoomable Real Scan + Hotspot / Diagnostic Choice) ============= */}
      {drill.type === 'spotter' && (
        <div className="space-y-3">
          <p className="text-[15px] font-semibold leading-snug">{drill.prompt}</p>
          {drill.hotspot && !answered && (
            <div className="text-xs text-amber-500 dark:text-amber-300 flex items-center gap-1.5">
              <Crosshair className="w-3.5 h-3.5" /> Bonus: Tap the finding on the image OR pick the diagnosis below.
            </div>
          )}
          <MediaViewer
            media={drill.media}
            annotations={drill.annotations}
            showAnnotations={answered}
            hotspotResult={
              drill.hotspot && (answered || hotspotClick)
                ? {
                    targetX: drill.hotspot.xPct,
                    targetY: drill.hotspot.yPct,
                    radius: drill.hotspot.radiusPct,
                    clickedX: hotspotClick?.x,
                    clickedY: hotspotClick?.y,
                    hit: hotspotClick?.hit,
                  }
                : undefined
            }
            onImageClickPct={
              drill.hotspot && !answered
                ? (x, y) => {
                    const dx = x - drill.hotspot!.xPct;
                    const dy = y - drill.hotspot!.yPct;
                    const hit = Math.sqrt(dx * dx + dy * dy) <= drill.hotspot!.radiusPct + 4;
                    setHotspotClick({ x, y, hit });
                    playSfx(hit ? 'correct' : 'tap', soundEnabled, hapticsEnabled);
                  }
                : undefined
            }
          />
          {hotspotClick && !answered && (
            <div className={`text-xs font-semibold px-3 py-1.5 rounded-lg ${hotspotClick.hit ? 'bg-emerald-500/15 text-emerald-400' : 'bg-amber-500/15 text-amber-300'}`}>
              {hotspotClick.hit ? '🎯 Hotspot hit! Now confirm the diagnosis below:' : `Close! Hint: ${drill.hotspot?.hint}`}
            </div>
          )}
          <div className="space-y-2">
            {drill.options.map((opt, idx) => {
              const isCorrect = idx === drill.answerIndex;
              const isPicked = idx === pickedIdx;
              let cls = 'bg-[var(--bg-subtle)] border-[var(--border)] hover:border-[var(--accent)]';
              if (answered) {
                if (isCorrect) cls = 'bg-emerald-500/15 border-emerald-500';
                else if (isPicked) cls = 'bg-rose-500/15 border-rose-500';
                else cls = 'bg-[var(--bg-subtle)] border-[var(--border)] opacity-55';
              }
              return (
                <button
                  key={idx}
                  type="button"
                  disabled={answered}
                  onClick={() => {
                    setPickedIdx(idx);
                    finish(idx === drill.answerIndex);
                  }}
                  className={`w-full text-left p-3 rounded-xl border text-sm flex items-center gap-3 ${cls}`}
                >
                  <span className="w-6 h-6 rounded-lg bg-black/10 dark:bg-white/10 font-mono text-xs font-bold flex items-center justify-center shrink-0">
                    {String.fromCharCode(65 + idx)}
                  </span>
                  <span className="flex-1" dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(opt) }} />
                </button>
              );
            })}
          </div>
          {answered && (
            <div className={`p-3 rounded-xl border text-sm leading-relaxed ${wasCorrect ? 'bg-emerald-500/10 border-emerald-500/30' : 'bg-rose-500/10 border-rose-500/30'}`}>
              <div className="font-bold mb-1 flex items-center gap-1.5">
                <Eye className="w-4 h-4" />
                {drill.findingTitle}
              </div>
              <span dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(drill.rationale) }} />
            </div>
          )}
        </div>
      )}

      {/* ============= 6. VIVA / OSCE (Progressive Multi-Stage + Rubric Checklist) ============= */}
      {drill.type === 'viva' && (
        <div className="space-y-3">
          <div>
            <span className="text-[11px] font-bold uppercase tracking-wider text-cyan-400">{drill.specialty}</span>
            <h3 className="text-base font-bold">{drill.title}</h3>
            <p className="text-sm text-[var(--text-muted)] mt-1 leading-relaxed">{drill.openingStem}</p>
          </div>
          <div className="flex gap-1.5 flex-wrap">
            {drill.stages.map((st, idx) => (
              <button
                key={idx}
                type="button"
                onClick={() => setVivaStageIdx(idx)}
                className={`px-2.5 py-1 rounded-full text-xs font-bold border ${
                  vivaStageIdx === idx
                    ? 'bg-cyan-500/20 text-cyan-300 border-cyan-500/50'
                    : vivaRevealed[idx]
                    ? 'bg-emerald-500/10 text-emerald-400 border-emerald-500/30'
                    : 'bg-[var(--bg-subtle)] text-[var(--text-muted)] border-[var(--border)]'
                }`}
              >
                {idx + 1}. {st.label}
              </button>
            ))}
          </div>
          {(() => {
            const st = drill.stages[vivaStageIdx];
            const isRev = Boolean(vivaRevealed[vivaStageIdx]);
            return (
              <div className="p-3.5 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] space-y-2.5">
                <div className="text-sm font-bold">{st.prompt}</div>
                {!isRev ? (
                  <button
                    type="button"
                    onClick={() => {
                      setVivaRevealed((r) => ({ ...r, [vivaStageIdx]: true }));
                      playSfx('flip', soundEnabled, hapticsEnabled);
                    }}
                    className="px-4 py-2 rounded-xl bg-cyan-500 text-slate-950 font-bold text-xs"
                  >
                    Say Answer Aloud → Check Examiner Rubric
                  </button>
                ) : (
                  <div className="space-y-2">
                    <div className="p-2.5 rounded-lg bg-cyan-500/10 border border-cyan-500/30 text-sm">
                      <strong className="text-cyan-400 block text-xs mb-0.5">EXAMINER MODEL ANSWER</strong>
                      {st.modelAnswer}
                    </div>
                    <div className="space-y-1.5">
                      <div className="text-[11px] font-bold uppercase tracking-wider text-[var(--text-muted)]">
                        Check every point you hit:
                      </div>
                      {st.keyPoints.map((kp, kIdx) => {
                        const ckKey = `${vivaStageIdx}-${kIdx}`;
                        return (
                          <label key={ckKey} className="flex items-start gap-2 text-xs sm:text-sm cursor-pointer">
                            <input
                              type="checkbox"
                              checked={Boolean(vivaChecks[ckKey])}
                              onChange={(e) => setVivaChecks((c) => ({ ...c, [ckKey]: e.target.checked }))}
                              className="mt-1 accent-emerald-500"
                            />
                            <span>{kp}</span>
                          </label>
                        );
                      })}
                    </div>
                  </div>
                )}
              </div>
            );
          })()}

          {drill.examinerTrap && Object.keys(vivaRevealed).length >= drill.stages.length && (
            <div className="p-3 rounded-xl bg-amber-500/10 border border-amber-500/30 text-xs sm:text-sm">
              <strong className="text-amber-400">Examiner Trap: </strong>
              {drill.examinerTrap}
            </div>
          )}

          {/* Optional Local-Key Gemini AI Viva Examiner */}
          <div className="rounded-xl p-3.5 bg-gradient-to-br from-sky-500/10 to-cyan-500/5 border border-cyan-500/30 space-y-2">
            <div className="flex items-center justify-between gap-2">
              <span className="text-[11px] font-black uppercase tracking-wider text-cyan-400 inline-flex items-center gap-1.5">
                <Sparkles className="w-3.5 h-3.5" /> AI Viva Examiner (Optional · Local Key)
              </span>
              {!getApiKey() && (
                <button
                  type="button"
                  onClick={() => setTab('settings')}
                  className="text-[10px] font-bold text-sky-400 hover:underline"
                >
                  Add Gemini Key in Settings →
                </button>
              )}
            </div>
            <textarea
              value={vivaDraft}
              onChange={(e) => setVivaDraft(e.target.value)}
              rows={2}
              placeholder="Type your spoken viva answer here (or use phone keyboard mic) to get graded 0–10 against the rubric..."
              className="w-full px-3 py-2 rounded-xl bg-[var(--bg-elevated)] border border-[var(--border)] text-xs sm:text-sm focus:outline-none focus:ring-2 focus:ring-cyan-400"
            />
            <button
              type="button"
              disabled={vivaAiBusy || !vivaDraft.trim()}
              onClick={async () => {
                setVivaAiBusy(true);
                setVivaAiErr(null);
                try {
                  const res = await gradeVivaWithGemini({
                    stationTitle: drill.title,
                    stem: drill.openingStem,
                    rubricPoints: drill.stages.flatMap((s) => s.keyPoints),
                    userAnswer: vivaDraft.trim(),
                    model: geminiModel || 'gemini-flash-latest',
                  });
                  setVivaAiRes(res);
                } catch (err) {
                  setVivaAiErr(err instanceof Error ? err.message : 'AI grading failed');
                }
                setVivaAiBusy(false);
              }}
              className="px-3.5 py-2 rounded-xl bg-cyan-500/20 hover:bg-cyan-500/30 border border-cyan-500/40 text-cyan-300 font-bold text-xs disabled:opacity-40 inline-flex items-center gap-1.5"
            >
              <Sparkles className="w-3.5 h-3.5" /> {vivaAiBusy ? 'Grading your viva...' : 'Grade My Answer (AI)'}
            </button>
            {vivaAiErr && <div className="text-xs text-rose-400">{vivaAiErr}</div>}
            {vivaAiRes && (
              <div className="rounded-xl p-3 bg-black/25 border border-cyan-500/30 space-y-1.5 text-xs">
                <div className="flex items-center justify-between font-black text-sm">
                  <span className="text-cyan-300">{vivaAiRes.verdict}</span>
                  <span className={`font-mono px-2 py-0.5 rounded-full ${vivaAiRes.score >= 7 ? 'bg-emerald-500/20 text-emerald-300' : 'bg-amber-500/20 text-amber-300'}`}>
                    {vivaAiRes.score}/{vivaAiRes.maxScore}
                  </span>
                </div>
                {vivaAiRes.hitPoints.length > 0 && (
                  <div className="text-emerald-300"><strong>Hit:</strong> {vivaAiRes.hitPoints.join(' · ')}</div>
                )}
                {vivaAiRes.missedPoints.length > 0 && (
                  <div className="text-rose-300"><strong>Missed:</strong> {vivaAiRes.missedPoints.join(' · ')}</div>
                )}
                {vivaAiRes.followUpTrap && (
                  <div className="text-amber-300"><strong>Follow-Up Question:</strong> {vivaAiRes.followUpTrap}</div>
                )}
              </div>
            )}
          </div>

          {!answered && (
            <button
              type="button"
              disabled={Object.keys(vivaRevealed).length === 0}
              onClick={() => {
                const totalPts = drill.stages.reduce((acc, s) => acc + s.keyPoints.length, 0);
                const hitPts = Object.values(vivaChecks).filter(Boolean).length;
                const ok = totalPts > 0 ? hitPts / totalPts >= 0.65 : true;
                finish(ok);
              }}
              className="w-full py-2.5 rounded-xl bg-cyan-500 text-slate-950 font-bold text-sm disabled:bg-[var(--bg-subtle)] disabled:text-[var(--text-muted)] disabled:border disabled:border-[var(--border)] disabled:cursor-not-allowed"
            >
              {Object.keys(vivaRevealed).length === 0
                ? 'Reveal at least 1 stage before scoring'
                : `Finish Viva Station & Score (${Object.values(vivaChecks).filter(Boolean).length}/${drill.stages.reduce((acc, s) => acc + s.keyPoints.length, 0)} Rubric Pts)`}
            </button>
          )}
          {answered && (
            <div className={`p-3 rounded-xl border text-sm ${wasCorrect ? 'bg-emerald-500/10 border-emerald-500/30' : 'bg-rose-500/10 border-rose-500/30'}`}>
              <strong>{wasCorrect ? '✓ Passed Viva Station! Examiner satisfied.' : '✗ Below 65% rubric — Red-Tagged for re-rehearsal.'}</strong>
            </div>
          )}
        </div>
      )}

      {/* ============= 7. LAB / ABG INTERPRETER ============= */}
      {drill.type === 'lab_interp' && (
        <div className="space-y-3">
          <div>
            <h3 className="text-base font-bold">{drill.title}</h3>
            <p className="text-sm text-[var(--text-muted)] mt-1 leading-relaxed">{drill.vignette}</p>
          </div>
          {drill.media && <MediaViewer media={drill.media} />}
          <div className="grid grid-cols-2 sm:grid-cols-3 gap-2">
            {drill.values.map((v, i) => (
              <div
                key={i}
                className={`rounded-xl p-2.5 border font-mono ${
                  v.flag === 'critical'
                    ? 'bg-rose-500/15 border-rose-500/50 text-rose-300'
                    : v.flag === 'high'
                    ? 'bg-amber-500/15 border-amber-500/40 text-amber-300'
                    : v.flag === 'low'
                    ? 'bg-sky-500/15 border-sky-500/40 text-sky-300'
                    : 'bg-[var(--bg-subtle)] border-[var(--border)]'
                }`}
              >
                <div className="text-[10px] uppercase tracking-wider opacity-75">{v.label}</div>
                <div className="text-base font-extrabold">{v.value}</div>
              </div>
            ))}
          </div>
          <div className="space-y-2.5">
            {drill.fields.map((f) => {
              const sel = slotPicks[f.key];
              return (
                <div key={f.key} className="space-y-1">
                  <div className="text-xs font-bold uppercase tracking-wider text-[var(--text-muted)] flex justify-between">
                    <span>{f.label}</span>
                    {answered && (
                      <span className={sel === f.correct ? 'text-emerald-500' : 'text-rose-500'}>
                        {sel === f.correct ? '✓' : `Ans: ${f.correct}`}
                      </span>
                    )}
                  </div>
                  <div className="flex flex-wrap gap-1.5">
                    {f.options.map((opt) => {
                      const isSel = sel === opt;
                      const isRight = opt === f.correct;
                      let cls = 'bg-[var(--bg-subtle)] border-[var(--border)] hover:border-[var(--accent)]';
                      if (!answered && isSel) cls = 'bg-indigo-500/20 border-indigo-400 font-bold';
                      if (answered) {
                        if (isRight) cls = 'bg-emerald-500/20 border-emerald-500 font-bold';
                        else if (isSel) cls = 'bg-rose-500/20 border-rose-500';
                        else cls = 'bg-[var(--bg-subtle)] border-[var(--border)] opacity-50';
                      }
                      return (
                        <button
                          key={opt}
                          type="button"
                          disabled={answered}
                          onClick={() => setSlotPicks((p) => ({ ...p, [f.key]: opt }))}
                          className={`px-3 py-1.5 rounded-lg border text-xs sm:text-sm ${cls}`}
                        >
                          <span dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(opt) }} />
                        </button>
                      );
                    })}
                  </div>
                </div>
              );
            })}
          </div>
          {!answered ? (
            <button
              type="button"
              disabled={Object.keys(slotPicks).length < drill.fields.length}
              onClick={() => {
                const ok = drill.fields.every((f) => slotPicks[f.key] === f.correct);
                finish(ok);
              }}
              className="w-full py-2.5 rounded-xl bg-indigo-500 text-white font-bold text-sm disabled:opacity-40"
            >
              Submit Interpretation
            </button>
          ) : (
            <div className={`p-3 rounded-xl border text-sm leading-relaxed ${wasCorrect ? 'bg-emerald-500/10 border-emerald-500/30' : 'bg-rose-500/10 border-rose-500/30'}`}>
              <strong className="block mb-1">{wasCorrect ? '✓ Accurate lab interpretation!' : '✗ Review breakdown:'}</strong>
              <span dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(drill.rationale) }} />
            </div>
          )}
        </div>
      )}

      {/* ============= 8. VIDEO CHECKPOINT ============= */}
      {drill.type === 'video_checkpoint' && (
        <div className="space-y-3">
          <div className="text-xs font-bold uppercase tracking-wider text-orange-400">
            Paused at {drill.pauseLabel} — {drill.title}
          </div>
          {drill.frameMedia && <MediaViewer media={drill.frameMedia} />}
          <p className="text-[15px] font-semibold">{drill.prompt}</p>
          <div className="space-y-2">
            {drill.options.map((opt, idx) => {
              const isCorrect = idx === drill.answerIndex;
              const isPicked = idx === pickedIdx;
              let cls = 'bg-[var(--bg-subtle)] border-[var(--border)] hover:border-[var(--accent)]';
              if (answered) {
                if (isCorrect) cls = 'bg-emerald-500/15 border-emerald-500';
                else if (isPicked) cls = 'bg-rose-500/15 border-rose-500';
                else cls = 'bg-[var(--bg-subtle)] border-[var(--border)] opacity-55';
              }
              return (
                <button
                  key={idx}
                  type="button"
                  disabled={answered}
                  onClick={() => {
                    setPickedIdx(idx);
                    finish(idx === drill.answerIndex);
                  }}
                  className={`w-full text-left p-3 rounded-xl border text-sm ${cls}`}
                >
                  <span dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(opt) }} />
                </button>
              );
            })}
          </div>
          {answered && (
            <div className={`p-3 rounded-xl border text-sm ${wasCorrect ? 'bg-emerald-500/10 border-emerald-500/30' : 'bg-rose-500/10 border-rose-500/30'}`}>
              <span dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(drill.rationale || '') }} />
            </div>
          )}
        </div>
      )}

      {/* Matched Abbreviations Quick Pills */}
      {matchedAbbrs.length > 0 && (
        <div className="flex flex-wrap gap-1.5 items-center pt-1">
          <span className="text-[10px] font-bold uppercase tracking-wider text-[var(--text-muted)]">Terms:</span>
          {matchedAbbrs.slice(0, 6).map((a) => (
            <button
              key={a.term}
              type="button"
              onClick={() => openLegend(a.term)}
              title={a.full}
              className="px-2 py-0.5 rounded-md text-[10px] font-mono font-bold bg-[var(--bg-subtle)] border border-[var(--border)] hover:border-[var(--accent)] text-[var(--accent)]"
            >
              {a.term}
            </button>
          ))}
        </div>
      )}

      {showSources && answered && <SourcesStrip sources={drill.sources} />}

      {answered && onNext && (
        <button
          type="button"
          onClick={onNext}
          className="w-full py-3 rounded-xl bg-[var(--accent)] text-white dark:text-slate-950 font-extrabold text-sm hover:opacity-95 shadow-lg"
        >
          {nextLabel}
        </button>
      )}
    </div>
  );
}
