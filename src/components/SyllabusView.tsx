import { useMemo, useState } from 'react';
import { CheckCircle2, ChevronRight, Search, ShieldAlert, Sparkles } from 'lucide-react';
import { useGameStore } from '@/store/useGameStore';
import { getModuleStats } from '@/lib/format';
import { getLegacyUpdateInfo } from '@/lib/legacyUpdates';
import { ModuleView } from './ModuleView';

const PRIORITIES = ['ALL', 'P1', 'P2', 'P3', 'P4', 'P5', 'P6'];

export function SyllabusView() {
  const modules = useGameStore((s) => s.modules);
  const videos = useGameStore((s) => s.videos);
  const progress = useGameStore((s) => s.state.progress);
  const originFilter = useGameStore((s) => s.state.settings.originFilter);
  const updateSettings = useGameStore((s) => s.updateSettings);
  const activeModuleId = useGameStore((s) => s.activeModuleId);
  const openModule = useGameStore((s) => s.openModule);

  const [priority, setPriority] = useState('ALL');
  const [query, setQuery] = useState('');

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    return modules.filter((m) => {
      if (originFilter !== 'all' && m.origin !== originFilter) return false;
      if (priority !== 'ALL' && m.priority !== priority) return false;
      if (
        q &&
        !m.title.toLowerCase().includes(q) &&
        !(m.subject || '').toLowerCase().includes(q) &&
        !(m.wing || '').toLowerCase().includes(q) &&
        !m.id.toLowerCase().includes(q)
      ) {
        return false;
      }
      return true;
    });
  }, [modules, originFilter, priority, query]);

  if (activeModuleId) {
    const mod = modules.find((m) => m.id === activeModuleId);
    if (mod) return <ModuleView key={mod.id} mod={mod} onBack={() => openModule(null)} />;
  }

  const legacyCount = modules.filter((m) => m.origin === 'legacy').length;
  const newCount = modules.filter((m) => m.origin === 'new').length;

  return (
    <div className="space-y-4 pop-in">
      <div className="card-surface rounded-2xl p-4 space-y-3">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div>
            <h1 className="text-xl font-black">Surgery &amp; JR1 Syllabus ({filtered.length})</h1>
            <p className="text-xs text-[var(--text-muted)]">
              View Existing ({legacyCount} classic JR1) and New ({newCount} expanded General Surgery) separately or together.
            </p>
          </div>
          <div className="flex gap-1 bg-[var(--bg-subtle)] p-1 rounded-xl border border-[var(--border)] text-xs font-bold">
            {([
              ['all', `All (${modules.length})`],
              ['legacy', `Existing (${legacyCount})`],
              ['new', `New (${newCount})`],
            ] as const).map(([val, lbl]) => (
              <button
                key={val}
                type="button"
                onClick={() => updateSettings({ originFilter: val })}
                className={`px-2.5 py-1 rounded-lg ${
                  originFilter === val ? 'bg-[var(--accent)] text-white dark:text-slate-950' : 'text-[var(--text-muted)]'
                }`}
              >
                {lbl}
              </button>
            ))}
          </div>
        </div>

        <div className="flex flex-col sm:flex-row gap-2">
          <div className="relative flex-1">
            <Search className="w-4 h-4 text-[var(--text-muted)] absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Search modules (e.g. appendicitis, breast, thyroid, hernia, ABG, ICD)..."
              className="w-full pl-9 pr-3 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] text-sm focus:outline-none focus:ring-2 focus:ring-[var(--accent)]"
            />
          </div>
          <div className="flex gap-1 overflow-x-auto pb-0.5">
            {PRIORITIES.map((p) => (
              <button
                key={p}
                type="button"
                onClick={() => setPriority(p)}
                className={`px-2.5 py-1.5 rounded-xl text-xs font-bold border shrink-0 ${
                  priority === p
                    ? 'bg-[var(--accent)] text-white dark:text-slate-950 border-[var(--accent)]'
                    : 'bg-[var(--bg-subtle)] border-[var(--border)] text-[var(--text-muted)]'
                }`}
              >
                {p}
              </button>
            ))}
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
        {filtered.map((m) => {
          const st = getModuleStats(m, progress);
          const legacyUpdate = getLegacyUpdateInfo(m, videos);
          return (
            <button
              key={m.id}
              type="button"
              onClick={() => openModule(m.id)}
              className="card-surface rounded-2xl p-4 text-left hover:border-[var(--accent)] transition-all flex flex-col justify-between gap-3 group"
            >
              <div className="space-y-1.5">
                <div className="flex items-center justify-between gap-2">
                  <div className="flex items-center gap-1.5 flex-wrap">
                    <span className="px-2 py-0.5 rounded-md text-[10px] font-black bg-[var(--accent-soft)] text-[var(--accent)]">
                      {m.priority}
                    </span>
                    {m.origin === 'new' ? (
                      <span className="inline-flex items-center gap-0.5 px-2 py-0.5 rounded-md text-[10px] font-bold bg-emerald-500/15 text-emerald-400">
                        <Sparkles className="w-2.5 h-2.5" /> NEW
                      </span>
                    ) : (
                      <>
                        <span className="px-2 py-0.5 rounded-md text-[10px] font-semibold bg-[var(--bg-subtle)] text-[var(--text-muted)]">
                          Existing
                        </span>
                        {legacyUpdate && (
                          <span
                            title={legacyUpdate.summary}
                            className="inline-flex items-center gap-0.5 px-2 py-0.5 rounded-md text-[10px] font-bold bg-amber-500/15 text-amber-600 dark:text-amber-300 border border-amber-500/30"
                          >
                            Updated
                          </span>
                        )}
                      </>
                    )}
                    {st.modCleared && (
                      <span className="inline-flex items-center gap-0.5 px-2 py-0.5 rounded-md text-[10px] font-bold bg-emerald-500/20 text-emerald-400">
                        <CheckCircle2 className="w-3 h-3" /> Cleared
                      </span>
                    )}
                  </div>
                  <ChevronRight className="w-4 h-4 text-[var(--text-muted)] group-hover:translate-x-0.5 transition-transform shrink-0" />
                </div>

                <h3 className="font-extrabold text-sm leading-snug">{m.title}</h3>
                <p className="text-[11px] text-[var(--text-muted)]">
                  {m.subject || m.wing || m.packTitle}
                </p>
              </div>

              <div className="space-y-1.5">
                <div className="flex items-center justify-between text-[11px] text-[var(--text-muted)]">
                  <span>
                    {st.briefingsRead}/{st.briefingsTotal} read · {st.masteredCount}/{st.drillsTotal} drills
                  </span>
                  {st.redTagCount > 0 ? (
                    <span className="text-rose-400 font-bold inline-flex items-center gap-0.5">
                      <ShieldAlert className="w-3 h-3" /> {st.redTagCount}
                    </span>
                  ) : (
                    <span className="font-mono font-bold text-[var(--accent)]">{st.pct}%</span>
                  )}
                </div>
                <div className="h-1.5 rounded-full bg-black/15 dark:bg-white/10 overflow-hidden">
                  <div
                    className={`h-full transition-all ${st.modCleared ? 'bg-emerald-400' : 'bg-[var(--accent)]'}`}
                    style={{ width: `${st.pct}%` }}
                  />
                </div>
              </div>
            </button>
          );
        })}
      </div>
    </div>
  );
}
