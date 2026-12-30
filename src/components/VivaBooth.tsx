import { useMemo, useState } from 'react';
import { FlaskConical, Stethoscope } from 'lucide-react';
import { useGameStore } from '@/store/useGameStore';
import { DrillRenderer } from './DrillRenderer';
import type { LabInterpDrill, VivaDrill } from '@/types/schema';

export function VivaBooth() {
  const allDrills = useGameStore((s) => s.allDrills);
  const recordDrillResult = useGameStore((s) => s.recordDrillResult);
  const [mode, setMode] = useState<'viva' | 'lab'>('viva');
  const [idx, setIdx] = useState(0);

  const vivas = useMemo(() => allDrills.filter((d): d is VivaDrill => d.type === 'viva'), [allDrills]);
  const labs = useMemo(() => allDrills.filter((d): d is LabInterpDrill => d.type === 'lab_interp'), [allDrills]);

  const pool = mode === 'viva' ? vivas : labs;
  const current = pool[idx % Math.max(1, pool.length)];

  return (
    <div className="max-w-3xl mx-auto space-y-4 pop-in">
      <div className="card-surface rounded-2xl p-4 flex flex-wrap items-center justify-between gap-3">
        <div>
          <h1 className="text-xl font-black flex items-center gap-2">
            <Stethoscope className="w-5 h-5 text-cyan-400" /> Viva, OSCE &amp; Lab Booth
          </h1>
          <p className="text-xs text-[var(--text-muted)]">
            Progressive examiner-style oral stations with rubric self-scoring + interactive ABG / Electrolyte / ECG labs.
          </p>
        </div>
        <div className="flex gap-1.5">
          <button
            type="button"
            onClick={() => {
              setMode('viva');
              setIdx(0);
            }}
            className={`px-3 py-1.5 rounded-xl text-xs font-bold inline-flex items-center gap-1.5 border ${
              mode === 'viva' ? 'bg-cyan-500 text-slate-950 border-cyan-500' : 'bg-[var(--bg-subtle)] border-[var(--border)]'
            }`}
          >
            <Stethoscope className="w-3.5 h-3.5" /> Viva ({vivas.length})
          </button>
          <button
            type="button"
            onClick={() => {
              setMode('lab');
              setIdx(0);
            }}
            className={`px-3 py-1.5 rounded-xl text-xs font-bold inline-flex items-center gap-1.5 border ${
              mode === 'lab' ? 'bg-indigo-500 text-white border-indigo-500' : 'bg-[var(--bg-subtle)] border-[var(--border)]'
            }`}
          >
            <FlaskConical className="w-3.5 h-3.5" /> Lab/ABG ({labs.length})
          </button>
        </div>
      </div>

      {current ? (
        <div className="space-y-2">
          <div className="text-xs font-mono text-[var(--text-muted)] px-1">
            Station {(idx % pool.length) + 1} / {pool.length}
          </div>
          <DrillRenderer
            drill={current}
            keyPrefix={`viva-${mode}-${idx}-`}
            onAnswered={(ok) => recordDrillResult(current, ok, 25)}
            onNext={() => setIdx((i) => (i + 1) % pool.length)}
            nextLabel={mode === 'viva' ? 'Next Viva Station →' : 'Next Lab Case →'}
          />
        </div>
      ) : (
        <div className="card-surface rounded-2xl p-6 text-center text-sm text-[var(--text-muted)]">
          No stations loaded yet.
        </div>
      )}
    </div>
  );
}
