import { useMemo, useState } from 'react';
import { CheckCircle2, ShieldAlert } from 'lucide-react';
import { useGameStore } from '@/store/useGameStore';
import { DrillRenderer } from './DrillRenderer';

export function RedTagQueue() {
  const allDrills = useGameStore((s) => s.allDrills);
  const progress = useGameStore((s) => s.state.progress);
  const recordDrillResult = useGameStore((s) => s.recordDrillResult);

  const redItems = useMemo(() => {
    return allDrills
      .filter((d) => progress[d.id]?.redTagged)
      .sort((a, b) => {
        const da = progress[a.id]?.nextReviewAt || '';
        const db = progress[b.id]?.nextReviewAt || '';
        return da.localeCompare(db);
      });
  }, [allDrills, progress]);

  const [sessionIds, setSessionIds] = useState<string[] | null>(null);
  const [idx, setIdx] = useState(0);

  const sessionDrill = useMemo(() => {
    if (!sessionIds) return null;
    const id = sessionIds[idx];
    return allDrills.find((d) => d.id === id) || null;
  }, [sessionIds, idx, allDrills]);

  if (sessionDrill && sessionIds) {
    return (
      <div className="max-w-3xl mx-auto space-y-3 pop-in">
        <div className="flex items-center justify-between px-1">
          <div className="text-xs font-bold text-rose-400 uppercase tracking-wider">
            Red-Tag Re-Test {idx + 1} / {sessionIds.length} · Full Interactive Mode
          </div>
          <button
            type="button"
            onClick={() => setSessionIds(null)}
            className="text-xs font-semibold text-[var(--text-muted)] hover:text-[var(--text)]"
          >
            ← Back to Queue
          </button>
        </div>
        {/* Uses the REAL DrillRenderer — NEVER flattens sequence/loadout/spotter/viva into flip cards! */}
        <DrillRenderer
          drill={sessionDrill}
          keyPrefix={`redtag-${idx}-`}
          onAnswered={(ok) => recordDrillResult(sessionDrill, ok, 22)}
          onNext={() => {
            if (idx + 1 >= sessionIds.length) setSessionIds(null);
            else setIdx((i) => i + 1);
          }}
          nextLabel={idx + 1 >= sessionIds.length ? 'Finish Red-Tag Boss Session ✓' : 'Next Red-Tag →'}
        />
      </div>
    );
  }

  return (
    <div className="max-w-4xl mx-auto space-y-4 pop-in">
      <div className="card-surface rounded-2xl p-5 flex flex-wrap items-center justify-between gap-3">
        <div>
          <h1 className="text-xl font-black flex items-center gap-2">
            <ShieldAlert className="w-5 h-5 text-rose-400" /> Red-Tag Boss Queue ({redItems.length})
          </h1>
          <p className="text-xs text-[var(--text-muted)] mt-0.5">
            Fixed bug! Every missed <strong>Sequence, Tray Loadout, Spotter, Viva, Lab &amp; MCQ</strong> replays in its <strong>true interactive format</strong> (no reveal-answer flattening!). Spaced rule: miss → +1d, 1st hit → +3d, 2nd hit → cleared!
          </p>
        </div>
        {redItems.length > 0 && (
          <button
            type="button"
            onClick={() => {
              setSessionIds(redItems.map((r) => r.id));
              setIdx(0);
            }}
            className="px-4 py-2.5 rounded-xl bg-rose-500 text-white font-black text-sm hover:opacity-90"
          >
            Clear Queue ({redItems.length}) →
          </button>
        )}
      </div>

      {redItems.length === 0 ? (
        <div className="card-surface rounded-2xl p-8 text-center space-y-2">
          <CheckCircle2 className="w-10 h-10 text-emerald-400 mx-auto" />
          <div className="font-extrabold text-base">Clean Board! Zero Red-Tags</div>
          <p className="text-xs text-[var(--text-muted)]">Any item missed in Shifts, Modules, Spotters, or Viva will queue up here automatically.</p>
        </div>
      ) : (
        <div className="space-y-2">
          {redItems.map((d) => {
            const p = progress[d.id];
            const promptText =
              d.type === 'mcq' || d.type === 'sequence' || d.type === 'spotter'
                ? d.prompt
                : d.type === 'flashcard'
                ? d.front
                : d.type === 'loadout'
                ? d.scenario
                : d.title;
            return (
              <button
                key={d.id}
                type="button"
                onClick={() => {
                  setSessionIds([d.id]);
                  setIdx(0);
                }}
                className="w-full card-surface rounded-xl p-3.5 text-left hover:border-rose-400 transition-all flex items-center justify-between gap-3"
              >
                <div className="min-w-0">
                  <div className="flex items-center gap-2 mb-1">
                    <span className="px-2 py-0.5 rounded text-[10px] font-bold uppercase bg-rose-500/15 text-rose-400">
                      {d.type}
                    </span>
                    <span className="text-[11px] font-mono text-[var(--text-muted)]">
                      Streak: {p?.correctStreak || 0}/2
                    </span>
                  </div>
                  <div className="text-sm font-semibold truncate">{promptText}</div>
                </div>
                <span className="text-xs font-bold text-rose-400 shrink-0">Replay →</span>
              </button>
            );
          })}
        </div>
      )}
    </div>
  );
}
