import { useRef } from 'react';
import {
  ArrowRight,
  Award,
  BookOpen,
  Calculator,
  Crosshair,
  Flame,
  History,
  Layers,
  PlayCircle,
  ShieldAlert,
  Siren,
  Sparkles,
  Stethoscope,
  Syringe,
  Trophy,
  Upload,
} from 'lucide-react';
import { useGameStore } from '@/store/useGameStore';
import { BADGES, getRankInfo, todayIsoDate } from '@/lib/format';

export function Dashboard() {
  const state = useGameStore((s) => s.state);
  const modules = useGameStore((s) => s.modules);
  const allDrills = useGameStore((s) => s.allDrills);
  const videos = useGameStore((s) => s.videos);
  const day1Skills = useGameStore((s) => s.day1Skills);
  const day1Log = useGameStore((s) => s.state.day1Log || {});
  const setTab = useGameStore((s) => s.setTab);
  const openModule = useGameStore((s) => s.openModule);
  const openLegend = useGameStore((s) => s.openLegend);
  const openCalc = useGameStore((s) => s.openCalc);
  const openRankModal = useGameStore((s) => s.openRankModal);
  const applySaveImport = useGameStore((s) => s.applySaveImport);
  const pushToast = useGameStore((s) => s.pushToast);

  const fileInputRef = useRef<HTMLInputElement>(null);

  const rank = getRankInfo(state.xp || 0);
  const today = todayIsoDate();
  const todayLog = state.dailyLog[today];
  const masteredCount = Object.values(state.progress).filter((p) => p?.mastered).length;
  const redTagCount = Object.values(state.progress).filter((p) => p?.redTagged).length;
  const legacyMods = modules.filter((m) => m.origin === 'legacy');
  const newMods = modules.filter((m) => m.origin === 'new');
  const clearedSet = new Set<string>();
  Object.values(state.dailyLog).forEach((d) => (d.modulesCleared || []).forEach((m) => clearedSet.add(m)));
  Object.entries(state.progress).forEach(([k, v]) => {
    if (v?.cleared) clearedSet.add(k);
  });

  const spotterCount = allDrills.filter((d) => d.type === 'spotter').length;
  const vivaCount = allDrills.filter((d) => d.type === 'viva').length;
  const labCount = allDrills.filter((d) => d.type === 'lab_interp').length;
  const day1Started = day1Skills.filter((sk) => {
    const l = day1Log[sk.id];
    return l && l.observed + l.supervised + l.independent > 0;
  }).length;

  const nextModule =
    modules.find((m) => !clearedSet.has(m.id) && (state.settings.originFilter === 'all' || m.origin === state.settings.originFilter)) ||
    modules[0];

  const handleImportFile = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    try {
      const text = await file.text();
      const parsed = JSON.parse(text);
      applySaveImport(parsed, 'merge');
    } catch {
      pushToast('Invalid save JSON file', 'danger');
    }
    e.target.value = '';
  };

  return (
    <div className="space-y-5 pop-in">
      {/* Import Save Banner (only when no progress imported yet) */}
      {Object.keys(state.progress).length === 0 && (
        <div className="rounded-2xl p-4 bg-gradient-to-r from-amber-500/15 via-sky-500/15 to-emerald-500/15 border border-amber-500/40 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <div className="font-extrabold text-sm flex items-center gap-2">
              <Upload className="w-4 h-4 text-amber-400" /> Bring over your latest <code>jr1_save.json</code> progress!
            </div>
            <p className="text-xs text-[var(--text-muted)] mt-0.5">
              One tap imports all your cleared modules, streak, Red-Tags, and mastery records into this game (keeps your higher XP).
            </p>
          </div>
          <div className="flex gap-2 shrink-0">
            <input ref={fileInputRef} type="file" accept=".json,application/json" className="hidden" onChange={handleImportFile} />
            <button
              type="button"
              onClick={() => fileInputRef.current?.click()}
              className="px-4 py-2 rounded-xl bg-amber-400 text-slate-950 font-extrabold text-xs hover:opacity-90"
            >
              Import jr1_save.json
            </button>
          </div>
        </div>
      )}

      {/* Hero Night Duty Command Card */}
      <section className="rounded-3xl p-5 sm:p-6 bg-gradient-to-br from-[#0b1b2d] via-[#0e2235] to-[#0a2b2e] border border-sky-500/30 text-white shadow-2xl relative overflow-hidden">
        <div className="absolute -right-16 -top-16 w-56 h-56 rounded-full bg-sky-500/10 blur-3xl pointer-events-none" />
        <div className="relative flex flex-col md:flex-row md:items-center justify-between gap-5">
          <div className="space-y-2 max-w-xl">
            <button
              type="button"
              onClick={openRankModal}
              className="inline-flex items-center gap-2 px-3 py-1.5 rounded-full bg-white/10 hover:bg-white/20 border border-white/20 text-[11px] font-bold transition-all cursor-pointer"
              title="Tap to see all Tiers (Bronze → Conqueror) & XP requirements"
            >
              <span
                className="px-1.5 py-0.5 rounded text-[9px] font-black text-slate-950"
                style={{ backgroundColor: rank.current.color }}
              >
                {rank.current.tierLabel}
              </span>
              <span>{rank.current.icon} {rank.current.name}</span>
              <span className="text-sky-300">· Lv.{rank.level}</span>
              <span className="text-emerald-300">· {state.xp.toLocaleString()} XP</span>
              <span className="text-white/60">▸</span>
            </button>
            <h1 className="text-2xl sm:text-3xl font-black tracking-tight leading-tight">
              General Surgery &amp; JR1 Night Duty Game
            </h1>
            <p className="text-xs sm:text-sm text-slate-300 leading-relaxed">
              Full residency RPG simulator with <strong className="text-white">{modules.length} modules</strong>,{' '}
              <strong className="text-white">{allDrills.length} interactive drills</strong> (true MCQs, step ordering, tray loadouts, image spotters, viva OSCE, lab interpreters), and real medical scans.
            </p>
            <button
              type="button"
              onClick={openRankModal}
              className="pt-1 flex items-center gap-2.5 w-full max-w-md group text-left"
              title="View full Tier Ladder"
            >
              <div className="flex-1 h-2 rounded-full bg-white/15 overflow-hidden">
                <div
                  className="h-full transition-all"
                  style={{
                    width: `${rank.pct}%`,
                    background: `linear-gradient(90deg, ${rank.current.color}, ${rank.next?.color || '#facc15'})`,
                  }}
                />
              </div>
              <span className="text-[11px] font-mono text-sky-200 group-hover:text-white underline-offset-2 group-hover:underline">
                {rank.next ? `${(rank.next.minXp - state.xp).toLocaleString()} XP to ${rank.next.tierLabel}` : 'CONQUEROR MAX'}
              </span>
            </button>
          </div>

          <div className="flex flex-col sm:flex-row md:flex-col gap-2.5 shrink-0">
            <button
              type="button"
              onClick={() => setTab('shift')}
              className="px-5 py-3.5 rounded-2xl bg-gradient-to-r from-rose-500 to-amber-500 text-white font-black text-sm shadow-lg hover:scale-[1.02] transition-transform inline-flex items-center justify-center gap-2"
            >
              <Siren className="w-5 h-5" /> Start Night Shift
            </button>
            {nextModule && (
              <button
                type="button"
                onClick={() => openModule(nextModule.id)}
                className="px-4 py-2.5 rounded-2xl bg-white/10 hover:bg-white/20 border border-white/20 text-white font-bold text-xs inline-flex items-center justify-center gap-1.5"
              >
                Resume: {nextModule.title.slice(0, 28)}{nextModule.title.length > 28 ? '…' : ''} <ArrowRight className="w-3.5 h-3.5" />
              </button>
            )}
          </div>
        </div>
      </section>

      {/* Core Stats Strip */}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-3">
        <div className="card-surface rounded-2xl p-3.5">
          <div className="text-[11px] font-bold text-[var(--text-muted)] uppercase flex items-center gap-1">
            <Trophy className="w-3.5 h-3.5 text-emerald-400" /> Cleared Modules
          </div>
          <div className="text-2xl font-black mt-1">
            {clearedSet.size}
            <span className="text-sm text-[var(--text-muted)] font-semibold"> / {modules.length}</span>
          </div>
        </div>
        <div className="card-surface rounded-2xl p-3.5">
          <div className="text-[11px] font-bold text-[var(--text-muted)] uppercase flex items-center gap-1">
            <Sparkles className="w-3.5 h-3.5 text-sky-400" /> Mastered Items
          </div>
          <div className="text-2xl font-black mt-1">{masteredCount}</div>
        </div>
        <button
          type="button"
          onClick={() => setTab('redtag')}
          className="card-surface rounded-2xl p-3.5 text-left hover:border-rose-500/60 transition-colors"
        >
          <div className="text-[11px] font-bold text-rose-400 uppercase flex items-center gap-1">
            <ShieldAlert className="w-3.5 h-3.5" /> Red-Tag Queue
          </div>
          <div className="text-2xl font-black mt-1">{redTagCount}</div>
        </button>
        <div className="card-surface rounded-2xl p-3.5">
          <div className="text-[11px] font-bold text-[var(--text-muted)] uppercase flex items-center gap-1">
            <Flame className="w-3.5 h-3.5 text-orange-400" /> Duty Streak
          </div>
          <div className="text-2xl font-black mt-1">
            {state.streak.days} <span className="text-xs text-[var(--text-muted)] font-semibold">days</span>
          </div>
          <div className="text-[10px] text-[var(--text-muted)]">{todayLog?.actions || 0} actions today</div>
        </div>
      </div>

      {/* Indian JR1 Day 1 Quick Access Banner + Offline Calculators */}
      <div className="grid grid-cols-1 lg:grid-cols-[1fr_auto] gap-3">
        <button
          type="button"
          onClick={() => setTab('day1')}
          className="w-full rounded-2xl p-4 text-left bg-gradient-to-r from-emerald-500/15 via-teal-500/10 to-sky-500/15 border border-emerald-500/40 hover:border-emerald-400 transition-all flex items-center justify-between gap-3"
        >
          <div className="min-w-0">
            <div className="inline-flex items-center gap-1.5 text-[10px] font-black uppercase tracking-wider text-emerald-600 dark:text-emerald-300">
              <Syringe className="w-3.5 h-3.5" /> New · Indian JR1 Day 1 Playbook
            </div>
            <div className="text-base sm:text-lg font-extrabold mt-0.5 leading-snug">
              IV Cannula, Foley, Ryle&apos;s, ABG, Vacutainers, ECG &amp; Ward Survival
            </div>
            <p className="text-xs text-[var(--text-muted)] mt-0.5">
              {day1Skills.length} step-by-step bedside guides with real photos, embedded OSCE videos, tickable trays, BMW 4-bin chart &amp; O/S/I logbook ({day1Started}/{day1Skills.length} started).
            </p>
          </div>
          <span className="px-3.5 py-2 rounded-xl bg-emerald-500 text-slate-950 font-black text-xs shrink-0 inline-flex items-center gap-1">
            Open Day 1 <ArrowRight className="w-3.5 h-3.5" />
          </span>
        </button>

        <button
          type="button"
          onClick={openCalc}
          className="rounded-2xl p-4 text-left bg-gradient-to-br from-amber-500/15 to-orange-500/10 border border-amber-500/40 hover:border-amber-400 transition-all flex lg:flex-col items-center lg:items-start justify-between gap-2 lg:w-52"
        >
          <div className="flex items-center gap-2">
            <Calculator className="w-5 h-5 text-amber-400 shrink-0" />
            <div>
              <div className="text-xs font-black text-amber-600 dark:text-amber-300 uppercase">Calculators</div>
              <div className="text-[11px] text-[var(--text-muted)]">Burns · ABG · 4-2-1 · 5 Scores</div>
            </div>
          </div>
          <span className="px-3 py-1.5 rounded-xl bg-amber-400 text-slate-950 font-black text-[11px] shrink-0">
            Open Calc
          </span>
        </button>
      </div>

      {/* Existing vs New Split Cards */}
      <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
        <button
          type="button"
          onClick={() => {
            useGameStore.getState().updateSettings({ originFilter: 'legacy' });
            setTab('syllabus');
          }}
          className="card-surface rounded-2xl p-4 text-left hover:border-[var(--accent)] transition-all flex items-center justify-between gap-3"
        >
          <div>
            <span className="text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded-full bg-[var(--bg-subtle)] text-[var(--text-muted)]">
              Existing · Classic JR1 Imported
            </span>
            <div className="text-lg font-extrabold mt-1.5">{legacyMods.length} Modules · P1–P6</div>
            <p className="text-xs text-[var(--text-muted)]">All original Night Duty content, 6-state phrases, 34 images &amp; verified citations intact.</p>
          </div>
          <Layers className="w-8 h-8 text-[var(--accent)] shrink-0 opacity-80" />
        </button>
        <button
          type="button"
          onClick={() => {
            useGameStore.getState().updateSettings({ originFilter: 'new' });
            setTab('syllabus');
          }}
          className="card-surface rounded-2xl p-4 text-left hover:border-emerald-500 transition-all flex items-center justify-between gap-3"
        >
          <div>
            <span className="text-[10px] font-bold uppercase tracking-wider px-2 py-0.5 rounded-full bg-emerald-500/15 text-emerald-400">
              New · Surgery Quest Expansion
            </span>
            <div className="text-lg font-extrabold mt-1.5">
              {newMods.length} Core Modules · {spotterCount} Spotters · {vivaCount} Viva
            </div>
            <p className="text-xs text-[var(--text-muted)]">Breast, Thyroid, Hernia, Upper GI, Colorectal, HPB/Vascular, {labCount} Lab/ABG labs &amp; Video Theater.</p>
          </div>
          <Sparkles className="w-8 h-8 text-emerald-400 shrink-0 opacity-90" />
        </button>
      </div>

      {/* Game Mode Tiles */}
      <section className="space-y-2.5">
        <h2 className="text-sm font-extrabold uppercase tracking-wider text-[var(--text-muted)] px-1">
          Game Modes
        </h2>
        <div className="grid grid-cols-2 lg:grid-cols-4 gap-3">
          <button
            type="button"
            onClick={() => setTab('spotters')}
            className="card-surface rounded-2xl p-4 text-left hover:border-rose-400 transition-all space-y-2"
          >
            <div className="w-10 h-10 rounded-xl bg-rose-500/15 text-rose-400 flex items-center justify-center">
              <Crosshair className="w-5 h-5" />
            </div>
            <div className="font-extrabold text-sm">Spotters &amp; Instruments</div>
            <p className="text-xs text-[var(--text-muted)]">{spotterCount} real scans + 33-instrument Identify &amp; Remember Atlas.</p>
          </button>

          <button
            type="button"
            onClick={() => setTab('videos')}
            className="card-surface rounded-2xl p-4 text-left hover:border-orange-400 transition-all space-y-2"
          >
            <div className="w-10 h-10 rounded-xl bg-orange-500/15 text-orange-400 flex items-center justify-center">
              <PlayCircle className="w-5 h-5" />
            </div>
            <div className="font-extrabold text-sm">Video Theater</div>
            <p className="text-xs text-[var(--text-muted)]">{videos.length + state.customVideos.length} procedure guides + offline storyboards.</p>
          </button>

          <button
            type="button"
            onClick={() => setTab('viva')}
            className="card-surface rounded-2xl p-4 text-left hover:border-cyan-400 transition-all space-y-2"
          >
            <div className="w-10 h-10 rounded-xl bg-cyan-500/15 text-cyan-400 flex items-center justify-center">
              <Stethoscope className="w-5 h-5" />
            </div>
            <div className="font-extrabold text-sm">Viva &amp; Lab Booth</div>
            <p className="text-xs text-[var(--text-muted)]">{vivaCount} OSCE stations &amp; {labCount} ABG/lab interpreters.</p>
          </button>

          <button
            type="button"
            onClick={() => openLegend('')}
            className="card-surface rounded-2xl p-4 text-left hover:border-[var(--accent)] transition-all space-y-2"
          >
            <div className="w-10 h-10 rounded-xl bg-[var(--accent-soft)] text-[var(--accent)] flex items-center justify-center">
              <BookOpen className="w-5 h-5" />
            </div>
            <div className="font-extrabold text-sm">Abbreviation Legend</div>
            <p className="text-xs text-[var(--text-muted)]">Searchable glossary for every short form in the syllabus.</p>
          </button>
        </div>
      </section>

      {/* Badges & Classic Switch */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        <section className="lg:col-span-2 card-surface rounded-2xl p-4 space-y-3">
          <div className="flex items-center justify-between">
            <h2 className="font-extrabold text-sm flex items-center gap-2">
              <Award className="w-4 h-4 text-amber-400" /> Residency Badges ({state.badges.length}/{BADGES.length})
            </h2>
          </div>
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-2">
            {BADGES.map((b) => {
              const unlocked = state.badges.includes(b.id);
              return (
                <div
                  key={b.id}
                  className={`rounded-xl p-2.5 border text-center transition-all ${
                    unlocked
                      ? 'bg-amber-500/10 border-amber-500/40'
                      : 'bg-[var(--bg-subtle)] border-[var(--border)] opacity-45 grayscale'
                  }`}
                  title={b.desc}
                >
                  <div className="text-xl">{b.icon}</div>
                  <div className="text-[11px] font-bold leading-tight mt-1">{b.title}</div>
                </div>
              );
            })}
          </div>
        </section>

        <section className="card-surface rounded-2xl p-4 flex flex-col justify-between gap-3">
          <div>
            <h2 className="font-extrabold text-sm flex items-center gap-2">
              <History className="w-4 h-4 text-amber-400" /> Recent Shifts &amp; Classic App
            </h2>
            {state.shiftHistory.length === 0 ? (
              <p className="text-xs text-[var(--text-muted)] mt-2">
                No shifts logged yet. Run your first Night Shift to populate your residency logbook!
              </p>
            ) : (
              <div className="space-y-1.5 mt-2">
                {state.shiftHistory.slice(0, 3).map((sh) => (
                  <div key={sh.id} className="flex items-center justify-between text-xs p-2 rounded-lg bg-[var(--bg-subtle)]">
                    <span className="font-semibold">{sh.mode}</span>
                    <span className="font-mono font-bold text-emerald-400">
                      {sh.grade} · +{sh.xpEarned} XP
                    </span>
                  </div>
                ))}
              </div>
            )}
          </div>
          <a
            href="./legacy/index.html"
            className="w-full py-2.5 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] hover:border-amber-400 text-xs font-bold text-center inline-flex items-center justify-center gap-1.5"
          >
            <History className="w-3.5 h-3.5 text-amber-400" /> Switch to Classic JR1 App
          </a>
        </section>
      </div>
    </div>
  );
}
