import {
  BookOpen,
  Calculator,
  Cloud,
  Crosshair,
  Flame,
  History,
  Home,
  Layers,
  Moon,
  PlayCircle,
  Settings,
  ShieldAlert,
  Siren,
  Stethoscope,
  Sun,
  Syringe,
  Zap,
} from 'lucide-react';
import { useGameStore } from '@/store/useGameStore';
import { getRankInfo } from '@/lib/format';
import type { NavTab } from '@/types/schema';

const NAV_ITEMS: { id: NavTab; label: string; icon: React.ReactNode }[] = [
  { id: 'dashboard', label: 'HQ', icon: <Home className="w-4 h-4" /> },
  { id: 'day1', label: 'Day 1', icon: <Syringe className="w-4 h-4" /> },
  { id: 'shift', label: 'Shift', icon: <Siren className="w-4 h-4" /> },
  { id: 'syllabus', label: 'Syllabus', icon: <Layers className="w-4 h-4" /> },
  { id: 'spotters', label: 'Spotters', icon: <Crosshair className="w-4 h-4" /> },
  { id: 'videos', label: 'Videos', icon: <PlayCircle className="w-4 h-4" /> },
  { id: 'viva', label: 'Viva', icon: <Stethoscope className="w-4 h-4" /> },
  { id: 'redtag', label: 'Red-Tag', icon: <ShieldAlert className="w-4 h-4" /> },
  { id: 'settings', label: 'Settings', icon: <Settings className="w-4 h-4" /> },
];

export function AppShell({ children }: { children: React.ReactNode }) {
  const activeTab = useGameStore((s) => s.activeTab);
  const setTab = useGameStore((s) => s.setTab);
  const state = useGameStore((s) => s.state);
  const combo = useGameStore((s) => s.sessionCombo);
  const updateSettings = useGameStore((s) => s.updateSettings);
  const openLegend = useGameStore((s) => s.openLegend);
  const openCalc = useGameStore((s) => s.openCalc);
  const abbrCount = useGameStore((s) => s.abbreviations.length);
  const openRankModal = useGameStore((s) => s.openRankModal);
  const cloudStatus = useGameStore((s) => s.cloudStatus);
  const toasts = useGameStore((s) => s.toasts);
  const dismissToast = useGameStore((s) => s.dismissToast);

  const rank = getRankInfo(state.xp || 0);
  const nowMs = Date.now();
  const redTagDueCount = Object.values(state.progress).filter(
    (p) => p?.redTagged && (!p.nextReviewAt || Date.parse(p.nextReviewAt) <= nowMs)
  ).length;

  return (
    <div className="min-h-screen flex flex-col">
      {/* Sticky Monitor Header */}
      <header className="sticky top-0 z-40 backdrop-blur-md bg-[var(--bg-elevated)]/90 border-b border-[var(--border)]">
        <div className="max-w-6xl mx-auto px-2.5 sm:px-4 py-2 flex items-center justify-between gap-1.5 sm:gap-2">
          {/* Brand + Clickable Rank/Level */}
          <div className="flex items-center gap-1.5 sm:gap-2 min-w-0">
            <button
              type="button"
              onClick={() => setTab('dashboard')}
              className="w-8 h-8 sm:w-9 sm:h-9 rounded-xl bg-gradient-to-br from-sky-500 to-emerald-500 text-slate-950 font-black flex items-center justify-center shadow shrink-0 text-xs sm:text-sm hover:scale-105 transition-transform"
              title="Home"
            >
              JR1
            </button>
            <button
              type="button"
              onClick={openRankModal}
              className="min-w-0 text-left group rounded-xl px-1 sm:px-1.5 py-0.5 hover:bg-[var(--bg-subtle)] transition-colors shrink-0"
              title="Click to view all Rank Tiers (Bronze → Conqueror) & XP rules"
            >
              <div className="font-extrabold text-xs sm:text-sm leading-tight flex items-center gap-1.5 whitespace-nowrap">
                <span className="hidden sm:inline">JR1 Surgery Quest</span>
                <span
                  className="text-[10px] font-mono font-black px-1.5 py-0.5 rounded text-slate-950 group-hover:scale-105 transition-transform"
                  style={{ backgroundColor: rank.current.color }}
                >
                  Lv.{rank.level}
                </span>
              </div>
              <div className="flex items-center gap-1 mt-0.5 whitespace-nowrap">
                <span className="text-[9.5px] sm:text-[11px] font-bold" style={{ color: rank.current.color }}>
                  {rank.current.icon} <span className="hidden sm:inline">{rank.current.name}</span>
                  <span className="sm:hidden">
                    {rank.current.tierLabel.length <= 6 ? rank.current.tierLabel : `${rank.current.tierLabel.slice(0, 4)}…`}
                  </span>
                </span>
                <div className="hidden sm:block w-16 h-1.5 rounded-full bg-black/15 dark:bg-white/10 overflow-hidden">
                  <div className="h-full transition-all" style={{ width: `${rank.pct}%`, backgroundColor: rank.current.color }} />
                </div>
                <span className="hidden md:inline text-[10px] font-mono text-[var(--text-muted)]">{state.xp} XP</span>
              </div>
            </button>
          </div>

          {/* Center Origin Filter (All / Existing / New) */}
          <div className="flex items-center rounded-xl p-0.5 bg-[var(--bg-subtle)] border border-[var(--border)] text-[11px] font-bold">
            {([
              ['all', 'All'],
              ['legacy', 'Old'],
              ['new', 'New'],
            ] as const).map(([val, label]) => (
              <button
                key={val}
                type="button"
                onClick={() => updateSettings({ originFilter: val })}
                className={`px-2 sm:px-2.5 py-1 rounded-lg transition-all ${
                  state.settings.originFilter === val
                    ? 'bg-[var(--accent)] text-white dark:text-slate-950 shadow-sm'
                    : 'text-[var(--text-muted)] hover:text-[var(--text)]'
                }`}
                title={val === 'legacy' ? 'Classic JR1 modules only' : val === 'new' ? 'New Surgery Quest modules only' : 'Show all content'}
              >
                {label}
              </button>
            ))}
          </div>

          {/* Right Action Controls */}
          <div className="flex items-center gap-1.5 shrink-0">
            {combo >= 2 && (
              <span className="hidden md:inline-flex items-center gap-1 px-2 py-1 rounded-lg bg-amber-500/15 border border-amber-500/40 text-amber-400 text-xs font-extrabold">
                <Zap className="w-3.5 h-3.5" /> {combo}x
              </span>
            )}
            <span className="hidden sm:inline-flex items-center gap-1 px-2 py-1 rounded-lg bg-orange-500/10 border border-orange-500/30 text-orange-500 dark:text-orange-300 text-xs font-bold">
              <Flame className="w-3.5 h-3.5" /> {state.streak.days}d
            </span>
            {cloudStatus !== 'idle' && (
              <button
                type="button"
                onClick={() => setTab('settings')}
                className="p-1.5 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] hover:border-sky-400"
                title={`Cloud Sync: ${cloudStatus}`}
                aria-label="Cloud Sync Status"
              >
                <Cloud
                  className={`w-4 h-4 ${
                    cloudStatus === 'synced'
                      ? 'text-emerald-400'
                      : cloudStatus === 'syncing'
                      ? 'text-sky-400 animate-pulse'
                      : cloudStatus === 'error'
                      ? 'text-rose-400'
                      : 'text-amber-400'
                  }`}
                />
              </button>
            )}
            <button
              type="button"
              onClick={openCalc}
              className="hidden sm:inline-flex px-2.5 py-1.5 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] hover:border-amber-400 text-xs font-bold items-center gap-1"
              title="Open Offline Bedside Calculators (Burns, ABG, 4-2-1 Fluids, Scores)"
              aria-label="Open Bedside Calculators"
            >
              <Calculator className="w-3.5 h-3.5 text-amber-400" />
              <span className="font-mono text-amber-600 dark:text-amber-300">Calc</span>
            </button>
            <button
              type="button"
              onClick={() => openLegend('')}
              className="px-1.5 sm:px-2.5 py-1.5 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] hover:border-teal-400 text-[11px] sm:text-xs font-bold inline-flex items-center gap-1"
              title={`Open Abbreviations & Full-Form Legend (${abbrCount} short forms)`}
              aria-label="Open Abbreviations Legend"
            >
              <BookOpen className="hidden sm:inline w-3.5 h-3.5 text-teal-400" />
              <span className="font-mono text-teal-600 dark:text-teal-300">Abbr</span>
            </button>
            <a
              href="./legacy/index.html"
              className="px-2 py-1.5 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] hover:border-amber-400 text-xs font-bold inline-flex items-center gap-1"
              title="1-button switch to Classic JR1 Night Duty app"
            >
              <History className="w-3.5 h-3.5 text-amber-400" />
              <span className="hidden lg:inline">Classic</span>
            </a>
            <button
              type="button"
              onClick={() => updateSettings({ theme: state.settings.theme === 'dark' ? 'light' : 'dark' })}
              className="p-1.5 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] hover:border-[var(--accent)]"
              title="Toggle Dark / Light theme"
              aria-label="Toggle Dark or Light theme"
            >
              {state.settings.theme === 'dark' ? <Sun className="w-4 h-4 text-amber-300" /> : <Moon className="w-4 h-4 text-slate-600" />}
            </button>
            <button
              type="button"
              onClick={() => setTab('settings')}
              className="md:hidden p-1.5 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] hover:border-[var(--accent)]"
              title="Settings, Backup & Offline Cache"
              aria-label="Settings"
            >
              <Settings className="w-4 h-4" />
            </button>
          </div>
        </div>

        {/* Desktop Nav Tabs */}
        <nav className="hidden md:block border-t border-[var(--border)]/60">
          <div className="max-w-6xl mx-auto px-4 flex items-center gap-1 overflow-x-auto">
            {NAV_ITEMS.map((item) => {
              const active = activeTab === item.id;
              return (
                <button
                  key={item.id}
                  type="button"
                  onClick={() => setTab(item.id)}
                  className={`relative px-3.5 py-2 text-xs font-bold inline-flex items-center gap-1.5 transition-colors whitespace-nowrap ${
                    active ? 'text-[var(--accent)]' : 'text-[var(--text-muted)] hover:text-[var(--text)]'
                  }`}
                >
                  {item.icon}
                  {item.label}
                  {item.id === 'redtag' && redTagDueCount > 0 && (
                    <span className="ml-0.5 px-1.5 py-0.2 rounded-full bg-rose-500 text-white text-[10px] font-black">
                      {redTagDueCount}
                    </span>
                  )}
                  {active && <span className="absolute bottom-0 left-2 right-2 h-0.5 rounded-full bg-[var(--accent)]" />}
                </button>
              );
            })}
          </div>
        </nav>
      </header>

      {/* Main Content */}
      <main className="flex-1 w-full max-w-6xl mx-auto px-3 sm:px-4 py-4 pb-24 md:pb-8">
        {children}
      </main>

      {/* Mobile Bottom Nav (ALL tabs preserved — horizontal scroll on compact screens) */}
      <nav className="md:hidden fixed bottom-0 inset-x-0 z-40 backdrop-blur-md bg-[var(--bg-elevated)]/95 border-t border-[var(--border)] px-1 pb-[env(safe-area-inset-bottom)]">
        <div className="flex items-center gap-0.5 overflow-x-auto no-scrollbar py-1.5">
          {NAV_ITEMS.slice(0, 8).map((item) => {
            const active = activeTab === item.id;
            return (
              <button
                key={item.id}
                type="button"
                onClick={() => setTab(item.id)}
                className={`relative flex-1 min-w-[46px] flex flex-col items-center justify-center py-1 px-0.5 rounded-xl text-[9.5px] font-bold whitespace-nowrap shrink-0 ${
                  active
                    ? 'text-[var(--accent)] bg-[var(--accent-soft)]'
                    : item.id === 'day1'
                    ? 'text-emerald-600 dark:text-emerald-300'
                    : 'text-[var(--text-muted)]'
                }`}
              >
                {item.icon}
                <span className="mt-0.5 leading-none">{item.label}</span>
                {item.id === 'redtag' && redTagDueCount > 0 && (
                  <span className="absolute top-0 right-0.5 w-3.5 h-3.5 rounded-full bg-rose-500 text-white text-[8px] font-black flex items-center justify-center">
                    {redTagDueCount > 9 ? '9+' : redTagDueCount}
                  </span>
                )}
              </button>
            );
          })}
        </div>
      </nav>

      {/* Toasts (bottom-right so they NEVER cover nav tabs!) */}
      <div className="fixed bottom-20 md:bottom-5 right-3 z-[80] space-y-2 pointer-events-none max-w-xs w-[calc(100vw-24px)]">
        {toasts.map((t) => (
          <button
            key={t.id}
            type="button"
            onClick={() => dismissToast(t.id)}
            className={`pointer-events-auto w-full text-left px-3.5 py-2.5 rounded-xl text-xs font-bold shadow-xl border backdrop-blur-md pop-in ${
              t.tone === 'ok'
                ? 'bg-emerald-950/90 text-emerald-200 border-emerald-500/50'
                : t.tone === 'warn'
                ? 'bg-amber-950/90 text-amber-200 border-amber-500/50'
                : t.tone === 'danger'
                ? 'bg-rose-950/90 text-rose-200 border-rose-500/50'
                : 'bg-slate-900/90 text-sky-200 border-sky-500/40'
            }`}
          >
            {t.message}
          </button>
        ))}
      </div>
    </div>
  );
}
