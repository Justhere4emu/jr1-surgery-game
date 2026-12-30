import { useMemo, useState } from 'react';
import { Clock, RotateCcw, Siren, Trophy, Zap } from 'lucide-react';
import { useGameStore } from '@/store/useGameStore';
import { DrillRenderer } from './DrillRenderer';
import { CasePlayer } from './CasePlayer';
import type { CaseDef, DrillItem } from '@/types/schema';
import { playSfx } from '@/lib/audio';

type ShiftRound =
  | { kind: 'drill'; item: DrillItem; callTime: string; ward: string }
  | { kind: 'case'; item: CaseDef; callTime: string; ward: string };

const WARDS = ['Casualty Resus Bay', 'Surgical Ward 3B', 'ICU Bed 4', 'OT Pre-Op Holding', 'Pediatric ER', 'Emergency CT Console'];
const TIMES = ['23:15', '00:40', '01:55', '03:10', '04:25', '05:45'];

function pickRandom<T>(arr: T[], count: number): T[] {
  const copy = [...arr];
  for (let i = copy.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy.slice(0, count);
}

export function ShiftMode() {
  const modules = useGameStore((s) => s.modules);
  const allDrills = useGameStore((s) => s.allDrills);
  const originFilter = useGameStore((s) => s.state.settings.originFilter);
  const soundEnabled = useGameStore((s) => s.state.settings.soundEnabled);
  const hapticsEnabled = useGameStore((s) => s.state.settings.hapticsEnabled);
  const recordDrillResult = useGameStore((s) => s.recordDrillResult);
  const addShiftRecord = useGameStore((s) => s.addShiftRecord);
  const resetCombo = useGameStore((s) => s.resetCombo);
  const openRankModal = useGameStore((s) => s.openRankModal);
  const combo = useGameStore((s) => s.sessionCombo);

  const [rounds, setRounds] = useState<ShiftRound[] | null>(null);
  const [shiftLabel, setShiftLabel] = useState('Standard Duty Shift');
  const [scoredRounds, setScoredRounds] = useState<Set<number>>(new Set());
  const [idx, setIdx] = useState(0);
  const [score, setScore] = useState(0);
  const [peakCombo, setPeakCombo] = useState(0);
  const [finished, setFinished] = useState(false);

  const availablePool = useMemo(() => {
    const drills = allDrills.filter((d) => originFilter === 'all' || d.origin === originFilter);
    const cases = modules
      .filter((m) => originFilter === 'all' || m.origin === originFilter)
      .flatMap((m) => m.cases || []);
    return { drills, cases };
  }, [allDrills, modules, originFilter]);

  const startShift = (kind: 'standard' | 'trauma_blitz' | 'mixed_boss') => {
    playSfx('pager', soundEnabled, hapticsEnabled);
    resetCombo();
    const { drills, cases } = availablePool;

    const spotters = drills.filter((d) => d.type === 'spotter');
    const seqs = drills.filter((d) => d.type === 'sequence');
    const loadouts = drills.filter((d) => d.type === 'loadout');
    const labs = drills.filter((d) => d.type === 'lab_interp');
    const mcqs = drills.filter((d) => d.type === 'mcq');

    let picked: ShiftRound[] = [];
    const topUp = (current: DrillItem[], targetCount: number): DrillItem[] => {
      const usedIds = new Set(current.map((d) => d.id));
      const extras = pickRandom(
        [...mcqs, ...seqs, ...loadouts, ...labs, ...spotters].filter((d) => !usedIds.has(d.id)),
        Math.max(0, targetCount - current.length)
      );
      return [...current, ...extras];
    };

    if (kind === 'trauma_blitz') {
      const ds = pickRandom([...mcqs, ...seqs, ...loadouts, ...spotters, ...labs], 5);
      picked = ds.map((d, i) => ({ kind: 'drill', item: d, callTime: TIMES[i], ward: WARDS[i % WARDS.length] }));
    } else if (kind === 'mixed_boss') {
      const chosenDrills = topUp(
        [
          ...pickRandom(spotters, 2),
          ...pickRandom(seqs, 1),
          ...pickRandom(loadouts, 1),
          ...pickRandom(labs, 1),
          ...pickRandom(mcqs, 1),
        ].slice(0, 5),
        5
      );
      picked = chosenDrills.map((d, i) => ({
        kind: 'drill',
        item: d,
        callTime: TIMES[i],
        ward: WARDS[i % WARDS.length],
      }));
      if (cases.length > 0) {
        const c = pickRandom(cases, 1)[0];
        picked.splice(Math.min(2, picked.length), 0, { kind: 'case', item: c, callTime: '02:30', ward: 'Trauma Bay 1' });
      }
    } else {
      const chosenDrills = topUp(
        [
          ...pickRandom(spotters, 1),
          ...pickRandom(seqs, 1),
          ...pickRandom(loadouts, 1),
          ...pickRandom(mcqs, 1),
        ],
        4
      );
      picked = chosenDrills.map((d, i) => ({
        kind: 'drill',
        item: d,
        callTime: TIMES[i],
        ward: WARDS[i % WARDS.length],
      }));
      if (cases.length > 0) {
        const c = pickRandom(cases, 1)[0];
        picked.push({ kind: 'case', item: c, callTime: '04:45', ward: 'Surgical ICU' });
      }
    }

    if (picked.length === 0) return;

    const labelMap = {
      standard: 'Standard Duty Shift',
      mixed_boss: 'Full Boss Night',
      trauma_blitz: 'Rapid Pager Blitz',
    };
    setShiftLabel(labelMap[kind]);
    setScoredRounds(new Set());
    setRounds(picked);
    setIdx(0);
    setScore(0);
    setPeakCombo(0);
    setFinished(false);
  };

  const advance = () => {
    if (!rounds) return;
    if (idx + 1 >= rounds.length) {
      setFinished(true);
      const pct = rounds.length > 0 ? Math.round((score / rounds.length) * 100) : 0;
      const grade = pct >= 90 ? 'S' : pct >= 75 ? 'A' : pct >= 55 ? 'B' : 'C';
      const xpEarned = score * 30 + (grade === 'S' ? 100 : grade === 'A' ? 60 : 25);
      addShiftRecord({
        mode: shiftLabel,
        score,
        maxScore: rounds.length,
        grade,
        xpEarned,
        itemsCount: rounds.length,
        maxCombo: peakCombo,
      });
      playSfx('clear', soundEnabled, hapticsEnabled);
    } else {
      setIdx((i) => i + 1);
      playSfx('pager', soundEnabled, hapticsEnabled);
    }
  };

  if (!rounds) {
    return (
      <div className="space-y-4 pop-in">
        <div className="rounded-3xl p-6 bg-gradient-to-br from-[#1f0d16] via-[#131d2e] to-[#0c1927] border border-rose-500/35 text-white">
          <div className="flex items-center gap-2 text-rose-400 text-xs font-extrabold uppercase tracking-widest mb-1">
            <Siren className="w-4 h-4" /> On-Call Pager Simulator
          </div>
          <h1 className="text-2xl font-black">Pick Your Night Shift</h1>
          <p className="text-sm text-slate-300 mt-1 max-w-2xl">
            Every shift pages you with real multi-format calls — <strong>interactive sequences, tray loadouts, image spotters, lab interpreters, MCQs, and branching ward cases</strong>. No question is ever flattened into reveal-answer!
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div className="card-surface rounded-2xl p-5 flex flex-col justify-between gap-4 border-sky-500/30">
            <div>
              <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold bg-sky-500/15 text-sky-400">
                5 CALLS · ~8 MIN
              </span>
              <h2 className="text-lg font-extrabold mt-2">Standard Duty Shift</h2>
              <p className="text-xs text-[var(--text-muted)] mt-1">
                1 Spotter + 1 Sequence + 1 Tray Loadout + 1 MCQ + 1 live branching clinical case.
              </p>
            </div>
            <button
              type="button"
              onClick={() => startShift('standard')}
              className="w-full py-2.5 rounded-xl bg-sky-500 text-slate-950 font-black text-sm hover:opacity-90"
            >
              Take Pager →
            </button>
          </div>

          <div className="card-surface rounded-2xl p-5 flex flex-col justify-between gap-4 border-rose-500/30">
            <div>
              <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold bg-rose-500/15 text-rose-400">
                6 CALLS · HARDCORE
              </span>
              <h2 className="text-lg font-extrabold mt-2">Full Boss Night</h2>
              <p className="text-xs text-[var(--text-muted)] mt-1">
                2 Spotters + Sequence + Loadout + Lab/ABG Interpreter + Branching Trauma/Ward Case.
              </p>
            </div>
            <button
              type="button"
              onClick={() => startShift('mixed_boss')}
              className="w-full py-2.5 rounded-xl bg-rose-500 text-white font-black text-sm hover:opacity-90"
            >
              Accept Boss Shift →
            </button>
          </div>

          <div className="card-surface rounded-2xl p-5 flex flex-col justify-between gap-4 border-amber-500/30">
            <div>
              <span className="px-2.5 py-0.5 rounded-full text-[10px] font-bold bg-amber-500/15 text-amber-400">
                5 CALLS · FAST
              </span>
              <h2 className="text-lg font-extrabold mt-2">Rapid Pager Blitz</h2>
              <p className="text-xs text-[var(--text-muted)] mt-1">
                Quick-fire mixed drills for tea-break duty reps between cases.
              </p>
            </div>
            <button
              type="button"
              onClick={() => startShift('trauma_blitz')}
              className="w-full py-2.5 rounded-xl bg-amber-400 text-slate-950 font-black text-sm hover:opacity-90"
            >
              Start Blitz →
            </button>
          </div>
        </div>
      </div>
    );
  }

  if (finished) {
    const pct = Math.round((score / rounds.length) * 100);
    const grade = pct >= 90 ? 'S' : pct >= 75 ? 'A' : pct >= 55 ? 'B' : 'C';
    const gradeColor =
      grade === 'S' ? 'text-amber-400' : grade === 'A' ? 'text-emerald-400' : grade === 'B' ? 'text-sky-400' : 'text-rose-400';

    return (
      <div className="max-w-xl mx-auto card-surface rounded-3xl p-6 text-center space-y-4 pop-in">
        <Trophy className={`w-12 h-12 mx-auto ${gradeColor}`} />
        <div>
          <div className="text-xs font-bold uppercase tracking-widest text-[var(--text-muted)]">
            06:00 AM · Morning Handover Complete
          </div>
          <div className={`text-6xl font-black mt-1 ${gradeColor}`}>{grade}</div>
          <div className="text-sm text-[var(--text-muted)] mt-1">
            Score: <strong>{score}/{rounds.length}</strong> ({pct}%) · Peak Combo: <strong>{peakCombo}x</strong>
          </div>
        </div>
        <div className="p-3 rounded-xl bg-[var(--bg-subtle)] text-sm">
          {grade === 'S'
            ? 'Senior Reg is speechless. Clean shift, zero disasters, textbook calls.'
            : grade === 'A'
            ? 'Solid duty! Patients stabilized, consultant slept through the night.'
            : grade === 'B'
            ? 'Survived the night. Missed calls are now waiting on your Red-Tag board.'
            : 'Rough shift — hit Red-Tag Review before tomorrow night.'}
        </div>
        <div className="flex flex-col sm:flex-row gap-2">
          <button
            type="button"
            onClick={openRankModal}
            className="flex-1 py-3 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] hover:border-amber-400 font-bold text-sm inline-flex items-center justify-center gap-2"
          >
            <Trophy className="w-4 h-4 text-amber-400" /> View Tier Ladder
          </button>
          <button
            type="button"
            onClick={() => setRounds(null)}
            className="flex-1 py-3 rounded-xl bg-[var(--accent)] text-white dark:text-slate-950 font-extrabold text-sm inline-flex items-center justify-center gap-2"
          >
            <RotateCcw className="w-4 h-4" /> Take Another Shift
          </button>
        </div>
      </div>
    );
  }

  const cur = rounds[idx];

  return (
    <div className="max-w-3xl mx-auto space-y-4">
      {/* Live Pager Strip */}
      <div className="rounded-2xl p-3 bg-[#09131f] border border-rose-500/40 text-white flex flex-wrap items-center justify-between gap-2">
        <div className="flex items-center gap-2.5">
          <span className="px-2 py-0.5 rounded bg-rose-500 text-white text-[10px] font-black uppercase animate-pulse">
            PAGE {idx + 1}/{rounds.length}
          </span>
          <span className="font-mono text-xs text-amber-300 inline-flex items-center gap-1">
            <Clock className="w-3.5 h-3.5" /> {cur.callTime}
          </span>
          <span className="text-xs font-bold text-slate-200">{cur.ward}</span>
        </div>
        <div className="flex items-center gap-3 text-xs font-mono">
          <span className="text-emerald-400">Saved: {score}</span>
          {combo >= 2 && (
            <span className="text-amber-300 inline-flex items-center gap-0.5">
              <Zap className="w-3.5 h-3.5" /> {combo}x
            </span>
          )}
        </div>
      </div>

      {cur.kind === 'drill' ? (
        <DrillRenderer
          drill={cur.item}
          keyPrefix={`shift-${idx}-`}
          onAnswered={(ok) => {
            recordDrillResult(cur.item, ok, 25);
            if (ok && !scoredRounds.has(idx)) {
              setScoredRounds((s) => new Set(s).add(idx));
              setScore((s) => s + 1);
              setPeakCombo((c) => Math.max(c, useGameStore.getState().sessionCombo));
            }
          }}
          onNext={advance}
          nextLabel={idx + 1 >= rounds.length ? 'Finish Shift & Handover →' : 'Answer Next Page →'}
        />
      ) : (
        <CasePlayer
          caseDef={cur.item}
          onComplete={(_stab, _trust, won) => {
            if (!won) {
              resetCombo();
            } else if (!scoredRounds.has(idx)) {
              setScoredRounds((s) => new Set(s).add(idx));
              setScore((s) => s + 1);
            }
          }}
          onExit={advance}
        />
      )}
    </div>
  );
}
