import { useEffect, useMemo } from 'react';
import { BookOpen, Search, X } from 'lucide-react';
import { useGameStore } from '@/store/useGameStore';

export function LegendDrawer() {
  const open = useGameStore((s) => s.legendOpen);
  const query = useGameStore((s) => s.legendQuery);
  const setQuery = useGameStore((s) => s.setLegendQuery);
  const close = useGameStore((s) => s.closeLegend);
  const entries = useGameStore((s) => s.abbreviations);

  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') close();
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [open, close]);

  const grouped = useMemo(() => {
    const q = query.trim().toLowerCase();
    const filtered = entries.filter(
      (e) =>
        !q ||
        e.term.toLowerCase().includes(q) ||
        e.full.toLowerCase().includes(q) ||
        e.category.toLowerCase().includes(q) ||
        (e.note || '').toLowerCase().includes(q)
    );
    const map = new Map<string, typeof filtered>();
    for (const item of filtered) {
      const list = map.get(item.category) || [];
      list.push(item);
      map.set(item.category, list);
    }
    return Array.from(map.entries());
  }, [entries, query]);

  if (!open) return null;

  return (
    <div className="fixed inset-0 z-[90] flex justify-end bg-black/60 backdrop-blur-xs" onClick={close}>
      <aside
        className="w-full max-w-md h-full card-surface flex flex-col border-l border-[var(--border)] pop-in"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="p-4 border-b border-[var(--border)] flex items-center justify-between gap-2">
          <div className="flex items-center gap-2">
            <BookOpen className="w-5 h-5 text-[var(--accent)]" />
            <div>
              <h2 className="font-bold text-base leading-tight">Abbreviations Legend</h2>
              <p className="text-xs text-[var(--text-muted)]">{entries.length} surgical &amp; JR1 short forms explained</p>
            </div>
          </div>
          <button
            type="button"
            onClick={close}
            className="p-2 rounded-lg hover:bg-[var(--bg-subtle)]"
            aria-label="Close legend"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        <div className="p-3 border-b border-[var(--border)]">
          <div className="relative">
            <Search className="w-4 h-4 text-[var(--text-muted)] absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Search short form (e.g. ASBO, TG18, BNS, ICD, CVS)..."
              className="w-full pl-9 pr-8 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] text-sm focus:outline-none focus:ring-2 focus:ring-[var(--accent)]"
              autoFocus
            />
            {query && (
              <button
                type="button"
                onClick={() => setQuery('')}
                className="absolute right-2.5 top-1/2 -translate-y-1/2 text-[var(--text-muted)] hover:text-[var(--text)]"
              >
                <X className="w-4 h-4" />
              </button>
            )}
          </div>
        </div>

        <div className="flex-1 overflow-y-auto p-3 space-y-4">
          {grouped.length === 0 ? (
            <div className="text-sm text-[var(--text-muted)] text-center py-8">
              No short forms matching &ldquo;{query}&rdquo;.
            </div>
          ) : (
            grouped.map(([category, items]) => (
              <div key={category}>
                <div className="text-[11px] font-bold uppercase tracking-wider text-[var(--accent)] mb-1.5 px-1">
                  {category} ({items.length})
                </div>
                <div className="space-y-1.5">
                  {items.map((item) => (
                    <div
                      key={`${category}-${item.term}`}
                      className="rounded-xl p-2.5 bg-[var(--bg-subtle)] border border-[var(--border)]"
                    >
                      <div className="flex items-baseline gap-2">
                        <span className="font-mono font-extrabold text-xs px-1.5 py-0.5 rounded bg-[var(--accent-soft)] text-[var(--accent)] shrink-0">
                          {item.term}
                        </span>
                        <span className="text-sm font-semibold leading-snug">{item.full}</span>
                      </div>
                      {item.note && (
                        <p className="text-xs text-[var(--text-muted)] mt-1 leading-snug">{item.note}</p>
                      )}
                    </div>
                  ))}
                </div>
              </div>
            ))
          )}
        </div>
      </aside>
    </div>
  );
}
