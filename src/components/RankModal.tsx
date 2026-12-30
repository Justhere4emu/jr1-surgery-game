import { useEffect } from 'react';
import { Award, CheckCircle2, Lock, Sparkles, Trophy, X, Zap } from 'lucide-react';
import { useGameStore } from '@/store/useGameStore';
import { BADGES, RANKS, XP_RULES, getRankInfo } from '@/lib/format';

export function RankModal() {
  const open = useGameStore((s) => s.rankModalOpen);
  const close = useGameStore((s) => s.closeRankModal);
  const state = useGameStore((s) => s.state);
  const modules = useGameStore((s) => s.modules);
  const day1Skills = useGameStore((s) => s.day1Skills);
  const xp = state.xp || 0;
  const rank = getRankInfo(xp);

  const briefRead = Object.values(state.progress).filter((p) => p?.read).length;
  const casesDone = Object.values(state.progress).filter((p) => p?.completed).length;
  const mastered = Object.values(state.progress).filter((p) => p?.mastered).length;
  const clearedSet = new Set<string>();
  Object.values(state.dailyLog).forEach((d) => (d.modulesCleared || []).forEach((m) => clearedSet.add(m)));
  Object.entries(state.progress).forEach(([k, v]) => { if (v?.cleared) clearedSet.add(k); });
  const day1Started = day1Skills.filter((sk) => {
    const l = state.day1Log?.[sk.id];
    return l && l.observed + l.supervised + l.independent > 0;
  }).length;
  const earnedSet = new Set(state.badges || []);

  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') close();
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [open, close]);

  if (!open) return null;

  return (
    <div
      className="fixed inset-0 z-[95] bg-black/75 backdrop-blur-sm flex items-center justify-center p-3 sm:p-4"
      onClick={close}
    >
      <div
        className="w-full max-w-2xl max-h-[90vh] card-surface rounded-3xl overflow-hidden flex flex-col border border-[var(--border)] pop-in"
        onClick={(e) => e.stopPropagation()}
        role="dialog"
        aria-modal="true"
        aria-label="Residency Rank Ladder and XP Guide"
      >
        {/* Top Hero Banner */}
        <div
          className="p-5 sm:p-6 bg-gradient-to-br from-[#0b1524] via-[#101e31] to-[#1a1628] text-white border-b border-white/10 relative"
        >
          <button
            type="button"
            onClick={close}
            className="absolute top-4 right-4 p-2 rounded-full bg-white/10 hover:bg-white/20 text-white"
            aria-label="Close Rank Ladder"
          >
            <X className="w-5 h-5" />
          </button>

          <div className="flex flex-wrap items-center gap-3 pr-10">
            <div
              className="w-14 h-14 rounded-2xl flex items-center justify-center text-3xl border-2 shrink-0"
              style={{
                borderColor: rank.current.color,
                background: 'rgba(255,255,255,0.06)',
                boxShadow: `0 0 28px ${rank.current.glow}`,
              }}
            >
              {rank.current.icon}
            </div>
            <div className="min-w-0">
              <div className="flex items-center gap-2 flex-wrap">
                <span
                  className="px-2 py-0.5 rounded-full text-[10px] font-black tracking-widest uppercase text-slate-950"
                  style={{ backgroundColor: rank.current.color }}
                >
                  {rank.current.tierLabel} · LV.{rank.level}
                </span>
                <span className="text-xs font-mono text-slate-300">{xp.toLocaleString()} XP total</span>
              </div>
              <h2 className="text-xl sm:text-2xl font-black mt-0.5">{rank.current.name}</h2>
              <p className="text-xs text-slate-300">{rank.current.tagline}</p>
            </div>
          </div>

          <div className="mt-4 space-y-1.5">
            <div className="flex justify-between text-[11px] font-mono">
              <span className="text-slate-300">
                {rank.next
                  ? `Next: ${rank.next.tierLabel} — ${rank.next.name} (${rank.next.minXp.toLocaleString()} XP)`
                  : 'MAX TIER REACHED — SURGICAL CONQUEROR!'}
              </span>
              <span style={{ color: rank.current.color }} className="font-bold">
                {rank.next ? `${(rank.next.minXp - xp).toLocaleString()} XP left` : '100%'}
              </span>
            </div>
            <div className="h-2.5 rounded-full bg-white/15 overflow-hidden">
              <div
                className="h-full rounded-full transition-all duration-500"
                style={{
                  width: `${rank.pct}%`,
                  background: `linear-gradient(90deg, ${rank.current.color}, ${rank.next?.color || '#facc15'})`,
                }}
              />
            </div>
          </div>
        </div>

        {/* Scrollable Body */}
        <div className="flex-1 overflow-y-auto p-4 sm:p-5 space-y-5">
          {/* Live Progress Snapshot (learned from Classic Rank Ladder) */}
          <section className="grid grid-cols-2 sm:grid-cols-4 gap-2">
            <div className="rounded-xl p-2.5 bg-[var(--bg-subtle)] border border-[var(--border)] text-center">
              <div className="text-base font-black font-mono text-emerald-400">{clearedSet.size}/{modules.length}</div>
              <div className="text-[10px] font-bold text-[var(--text-muted)]">Modules Cleared</div>
            </div>
            <div className="rounded-xl p-2.5 bg-[var(--bg-subtle)] border border-[var(--border)] text-center">
              <div className="text-base font-black font-mono text-sky-400">{mastered}</div>
              <div className="text-[10px] font-bold text-[var(--text-muted)]">Drills Mastered</div>
            </div>
            <div className="rounded-xl p-2.5 bg-[var(--bg-subtle)] border border-[var(--border)] text-center">
              <div className="text-base font-black font-mono text-amber-400">{casesDone} · {briefRead}</div>
              <div className="text-[10px] font-bold text-[var(--text-muted)]">Cases · Briefings</div>
            </div>
            <div className="rounded-xl p-2.5 bg-[var(--bg-subtle)] border border-[var(--border)] text-center">
              <div className="text-base font-black font-mono text-teal-400">{day1Started}/{day1Skills.length}</div>
              <div className="text-[10px] font-bold text-[var(--text-muted)]">Day-1 Skills</div>
            </div>
          </section>

          {/* PUBG-style Tier Ladder */}
          <section className="space-y-2">
            <div className="text-xs font-extrabold uppercase tracking-wider text-[var(--text-muted)] flex items-center gap-1.5 px-1">
              <Trophy className="w-4 h-4 text-amber-400" /> All Residency Tiers (Bronze → Conqueror)
            </div>
            <div className="space-y-2">
              {RANKS.map((tier, i) => {
                const lv = i + 1;
                const unlocked = xp >= tier.minXp;
                const isCurrent = rank.level === lv;
                const nextTier = RANKS[i + 1];
                const rangeText = nextTier
                  ? `${tier.minXp.toLocaleString()} – ${(nextTier.minXp - 1).toLocaleString()} XP`
                  : `${tier.minXp.toLocaleString()}+ XP`;
                const needXp = Math.max(0, tier.minXp - xp);

                return (
                  <div
                    key={tier.name}
                    className={`rounded-2xl p-3 sm:p-3.5 border flex items-center gap-3 transition-all ${
                      isCurrent
                        ? 'bg-[var(--accent-soft)] border-2'
                        : unlocked
                        ? 'bg-emerald-500/5 border-emerald-500/30'
                        : 'bg-[var(--bg-subtle)] border-[var(--border)] opacity-75'
                    }`}
                    style={
                      isCurrent
                        ? { borderColor: tier.color, boxShadow: `0 0 22px ${tier.glow}` }
                        : undefined
                    }
                  >
                    <div
                      className="w-11 h-11 rounded-xl flex items-center justify-center text-2xl shrink-0 border"
                      style={{
                        borderColor: unlocked ? tier.color : 'var(--border)',
                        background: unlocked ? 'rgba(255,255,255,0.06)' : 'transparent',
                      }}
                    >
                      {tier.icon}
                    </div>

                    <div className="flex-1 min-w-0">
                      <div className="flex items-center gap-2 flex-wrap">
                        <span
                          className="text-[10px] font-black uppercase tracking-wider px-1.5 py-0.5 rounded text-slate-950"
                          style={{ backgroundColor: unlocked ? tier.color : '#64748b' }}
                        >
                          {tier.tierLabel}
                        </span>
                        <span className="font-extrabold text-sm">{tier.name}</span>
                        <span className="text-[11px] font-mono text-[var(--text-muted)]">Lv.{lv}</span>
                        {isCurrent && (
                          <span className="px-2 py-0.5 rounded-full text-[10px] font-black bg-[var(--accent)] text-white dark:text-slate-950 inline-flex items-center gap-0.5">
                            <Sparkles className="w-2.5 h-2.5" /> YOU
                          </span>
                        )}
                      </div>
                      <p className="text-xs text-[var(--text-muted)] mt-0.5 leading-snug">{tier.tagline}</p>
                    </div>

                    <div className="text-right shrink-0 space-y-0.5">
                      <div className="text-[11px] font-mono font-bold">{rangeText}</div>
                      {unlocked ? (
                        <div className="text-[10px] font-bold text-emerald-400 inline-flex items-center gap-1 justify-end">
                          <CheckCircle2 className="w-3.5 h-3.5" /> {isCurrent ? 'Active' : 'Cleared'}
                        </div>
                      ) : (
                        <div className="text-[10px] font-mono text-[var(--text-muted)] inline-flex items-center gap-1 justify-end">
                          <Lock className="w-3 h-3" /> +{needXp.toLocaleString()} XP
                        </div>
                      )}
                    </div>
                  </div>
                );
              })}
            </div>
          </section>

          {/* Badges Showcase */}
          <section className="space-y-2">
            <div className="text-xs font-extrabold uppercase tracking-wider text-[var(--text-muted)] flex items-center gap-1.5 px-1">
              <Award className="w-4 h-4 text-amber-400" /> Badges ({earnedSet.size} / {BADGES.length} Earned)
            </div>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-1.5">
              {BADGES.map((b) => {
                const earned = earnedSet.has(b.id);
                return (
                  <div
                    key={b.id}
                    className={`rounded-xl px-3 py-2 border flex items-center gap-2.5 text-xs ${
                      earned
                        ? 'bg-amber-500/10 border-amber-500/40'
                        : 'bg-[var(--bg-subtle)] border-[var(--border)] opacity-60'
                    }`}
                  >
                    <span className="text-lg shrink-0">{b.icon}</span>
                    <div className="min-w-0">
                      <div className={`font-extrabold leading-tight ${earned ? 'text-amber-500 dark:text-amber-300' : ''}`}>
                        {b.title}
                      </div>
                      <div className="text-[10.5px] text-[var(--text-muted)] leading-snug">{b.desc}</div>
                    </div>
                  </div>
                );
              })}
            </div>
          </section>

          {/* How to Earn XP */}
          <section className="space-y-2">
            <div className="text-xs font-extrabold uppercase tracking-wider text-[var(--text-muted)] flex items-center gap-1.5 px-1">
              <Zap className="w-4 h-4 text-sky-400" /> How to Climb Faster (XP Guide)
            </div>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-1.5">
              {XP_RULES.map((rule) => (
                <div
                  key={rule.action}
                  className="rounded-xl px-3 py-2 bg-[var(--bg-subtle)] border border-[var(--border)] flex items-center justify-between gap-2 text-xs"
                >
                  <span className="leading-snug">{rule.action}</span>
                  <span className="font-mono font-black text-emerald-400 shrink-0">{rule.xp}</span>
                </div>
              ))}
            </div>
          </section>
        </div>
      </div>
    </div>
  );
}
