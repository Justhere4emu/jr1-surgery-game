import { useMemo, useState } from 'react';
import { Crosshair, Shuffle, Wrench } from 'lucide-react';
import { useGameStore } from '@/store/useGameStore';
import { DrillRenderer } from './DrillRenderer';
import { InstrumentsAtlas } from './InstrumentsAtlas';
import type { SpotterDrill } from '@/types/schema';

export function SpotterArena() {
  const [subTab, setSubTab] = useState<'quiz' | 'instruments'>('quiz');
  const allDrills = useGameStore((s) => s.allDrills);
  const recordDrillResult = useGameStore((s) => s.recordDrillResult);
  const progress = useGameStore((s) => s.state.progress);

  const spotters = useMemo(
    () => allDrills.filter((d): d is SpotterDrill => d.type === 'spotter'),
    [allDrills]
  );

  const categories = useMemo(
    () => ['All', ...Array.from(new Set(spotters.map((s) => s.category)))],
    [spotters]
  );

  const [cat, setCat] = useState('All');
  const [idx, setIdx] = useState(0);
  const [shuffleSeed, setShuffleSeed] = useState(0);

  const pool = useMemo(() => {
    const base = cat === 'All' ? spotters : spotters.filter((s) => s.category === cat);
    if (shuffleSeed === 0) return base;
    const arr = [...base];
    let seed = shuffleSeed * 2654435761 >>> 0;
    for (let i = arr.length - 1; i > 0; i--) {
      seed = (seed * 1664525 + 1013904223) >>> 0;
      const j = seed % (i + 1);
      [arr[i], arr[j]] = [arr[j], arr[i]];
    }
    return arr;
  }, [spotters, cat, shuffleSeed]);

  const current = pool[idx % Math.max(1, pool.length)];
  const masteredCount = spotters.filter((s) => progress[s.id]?.mastered).length;

  return (
    <div className="max-w-3xl mx-auto space-y-4 pop-in">
      <div className="card-surface rounded-2xl p-4 flex flex-wrap items-center justify-between gap-3">
        <div>
          <h1 className="text-lg font-black flex items-center gap-2">
            <Crosshair className="w-5 h-5 text-rose-400" /> Image Spotter Arena
          </h1>
          <p className="text-xs text-[var(--text-muted)]">
            Real uncropped X-rays, CTs, USGs, ECGs, clinical photos &amp; instruments · {masteredCount}/{spotters.length} mastered
          </p>
        </div>
        <div className="flex items-center gap-2 flex-wrap">
          <div className="flex rounded-xl p-0.5 bg-[var(--bg-subtle)] border border-[var(--border)] text-xs font-bold">
            <button
              type="button"
              onClick={() => setSubTab('quiz')}
              className={`px-3 py-1.5 rounded-lg inline-flex items-center gap-1.5 ${
                subTab === 'quiz' ? 'bg-rose-500 text-white' : 'text-[var(--text-muted)]'
              }`}
            >
              <Crosshair className="w-3.5 h-3.5" /> Spotter Blitz ({spotters.length})
            </button>
            <button
              type="button"
              onClick={() => setSubTab('instruments')}
              className={`px-3 py-1.5 rounded-lg inline-flex items-center gap-1.5 ${
                subTab === 'instruments' ? 'bg-emerald-500 text-slate-950' : 'text-[var(--text-muted)]'
              }`}
            >
              <Wrench className="w-3.5 h-3.5" /> Instruments Atlas
            </button>
          </div>
          {subTab === 'quiz' && (
            <button
              type="button"
              onClick={() => {
                setShuffleSeed((s) => s + 13);
                setIdx(0);
              }}
              className="px-3 py-1.5 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] text-xs font-bold inline-flex items-center gap-1.5"
            >
              <Shuffle className="w-3.5 h-3.5" /> Shuffle
            </button>
          )}
        </div>
      </div>

      {subTab === 'instruments' ? (
        <InstrumentsAtlas />
      ) : (
        <>
          <div className="flex flex-wrap gap-1.5">
            {categories.map((c) => (
              <button
                key={c}
                type="button"
                onClick={() => {
                  setCat(c);
                  setIdx(0);
                }}
                className={`px-3 py-1 rounded-full text-xs font-bold border ${
                  cat === c
                    ? 'bg-rose-500 text-white border-rose-500'
                    : 'bg-[var(--bg-elevated)] border-[var(--border)] text-[var(--text-muted)]'
                }`}
              >
                {c}
              </button>
            ))}
          </div>

          {current ? (
            <div className="space-y-2">
              <div className="text-xs font-mono text-[var(--text-muted)] px-1">
                Spotter {(idx % pool.length) + 1} of {pool.length}
              </div>
              <DrillRenderer
                drill={current}
                keyPrefix={`spotter-${cat}-${shuffleSeed}-${idx}-`}
                onAnswered={(ok) => recordDrillResult(current, ok, 20)}
                onNext={() => setIdx((i) => (i + 1) % pool.length)}
                nextLabel="Next Real Scan →"
              />
            </div>
          ) : (
            <div className="card-surface rounded-2xl p-6 text-center text-sm text-[var(--text-muted)]">
              No spotters in this category yet.
            </div>
          )}
        </>
      )}
    </div>
  );
}
