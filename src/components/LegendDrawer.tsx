import { useEffect, useMemo, useRef, useState } from 'react';
import { BookOpen, Search, X } from 'lucide-react';
import { useGameStore } from '@/store/useGameStore';

const CATEGORIES = ['All', 'Clinical', 'Labs/Rad', 'Surgery', 'Guidelines', 'Law/Regional'] as const;

function normAbbr(s: string): string {
  return (s || '')
    .toLowerCase()
    .replace(/α/g, 'alpha')
    .replace(/β/g, 'beta')
    .replace(/γ/g, 'gamma')
    .replace(/[δΔ]/g, 'delta')
    .replace(/[µμ]/g, 'u')
    .replace(/⁺/g, '+')
    .replace(/⁻/g, '-')
    .replace(/²/g, '2')
    .replace(/³/g, '3')
    .replace(/₀/g, '0')
    .replace(/₁/g, '1')
    .replace(/₂/g, '2')
    .replace(/₃/g, '3')
    .replace(/₄/g, '4')
    .replace(/[–—]/g, '-')
    .replace(/→/g, '->');
}

function squashAbbr(s: string): string {
  return normAbbr(s).replace(/[\s'()[\]\-/.,:+]+/g, '');
}

export function LegendDrawer() {
  const open = useGameStore((s) => s.legendOpen);
  const query = useGameStore((s) => s.legendQuery);
  const setQuery = useGameStore((s) => s.setLegendQuery);
  const close = useGameStore((s) => s.closeLegend);
  const entries = useGameStore((s) => s.abbreviations);
  const [cat, setCat] = useState<(typeof CATEGORIES)[number]>('All');
  const prevOpenRef = useRef(false);

  // Escape key closes drawer via unified history handler
  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') close();
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [open, close]);

  // Reset category filter ONLY when drawer opens with a pre-filled query (never while typing!)
  useEffect(() => {
    if (open && !prevOpenRef.current && query.trim()) {
      setCat('All');
    }
    prevOpenRef.current = open;
  }, [open, query]);

  const filtered = useMemo(() => {
    const rawQ = query.trim();
    const q = normAbbr(rawQ);
    const qs = squashAbbr(rawQ);
    return entries
      .filter((e) => {
        if (cat !== 'All' && e.category !== cat) return false;
        if (!q) return true;
        const fields = [e.term, e.full, e.category, e.note || ''];
        return fields.some((f) => normAbbr(f).includes(q) || (qs.length >= 2 && squashAbbr(f).includes(qs)));
      })
      .sort((a, b) => a.term.localeCompare(b.term));
  }, [entries, query, cat]);

  if (!open) return null;

  return (
    <div
      className="fixed inset-0 z-[90] flex justify-end bg-black/60 backdrop-blur-xs"
      onClick={close}
    >
      <aside
        className="w-full max-w-md h-full card-surface flex flex-col border-l border-[var(--border)] pop-in"
        onClick={(e) => e.stopPropagation()}
        role="dialog"
        aria-label="Abbreviations and Full-Form Legend"
      >
        {/* Header */}
        <div className="p-4 border-b border-[var(--border)] flex items-center justify-between gap-2">
          <div className="flex items-center gap-2.5 min-w-0">
            <div className="w-9 h-9 rounded-xl bg-teal-500/15 border border-teal-500/35 flex items-center justify-center shrink-0">
              <BookOpen className="w-4 h-4 text-teal-500 dark:text-teal-300" />
            </div>
            <div className="min-w-0">
              <h2 className="font-bold text-base leading-tight truncate">Abbreviations &amp; Full-Form Legend</h2>
              <p className="text-xs font-mono text-[var(--text-muted)]">
                {filtered.length} / {entries.length} short forms shown
              </p>
            </div>
          </div>
          <button
            type="button"
            onClick={close}
            className="p-2 rounded-lg hover:bg-[var(--bg-subtle)] shrink-0"
            aria-label="Close abbreviations drawer"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Search Input + Horizontal Category Chips */}
        <div className="p-3 border-b border-[var(--border)] space-y-2.5">
          <div className="relative">
            <Search className="w-4 h-4 text-[var(--text-muted)] absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Search code, full form, category, or note..."
              className="w-full pl-9 pr-8 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] text-sm focus:outline-none focus:ring-2 focus:ring-teal-400"
              autoFocus
            />
            {query && (
              <button
                type="button"
                onClick={() => setQuery('')}
                className="absolute right-2.5 top-1/2 -translate-y-1/2 text-[var(--text-muted)] hover:text-[var(--text)]"
                aria-label="Clear search"
              >
                <X className="w-4 h-4" />
              </button>
            )}
          </div>

          <div className="flex flex-wrap gap-1.5">
            {CATEGORIES.map((c) => {
              const active = cat === c;
              return (
                <button
                  key={c}
                  type="button"
                  onClick={() => setCat(c)}
                  className={`px-2.5 py-1 rounded-full text-xs font-bold border whitespace-nowrap shrink-0 transition-all ${
                    active
                      ? 'bg-teal-500 text-slate-950 border-teal-500 shadow-sm'
                      : 'bg-[var(--bg-subtle)] border-[var(--border)] text-[var(--text-muted)] hover:border-teal-400/60'
                  }`}
                >
                  {c}
                </button>
              );
            })}
          </div>
        </div>

        {/* Alphabetical Rows (100% XSS-safe React text rendering) */}
        <div className="flex-1 overflow-y-auto p-3 space-y-1.5">
          {filtered.length === 0 ? (
            <div className="text-sm text-[var(--text-muted)] text-center py-10">
              No short forms matching &ldquo;{query}&rdquo;
              {cat !== 'All' ? ` in ${cat}` : ''}.
            </div>
          ) : (
            filtered.map((item) => {
              const isWideCode = item.term.length > 14;
              return (
                <div
                  key={item.term}
                  className="rounded-xl p-2.5 bg-[var(--bg-subtle)] border border-[var(--border)] overflow-hidden"
                >
                  <div className="flex items-start justify-between gap-2">
                    <div className={`min-w-0 flex-1 ${isWideCode ? 'flex flex-col gap-1' : 'flex items-baseline gap-2 flex-wrap'}`}>
                      <span className="font-mono font-extrabold text-xs px-2 py-0.5 rounded-md bg-teal-500/15 text-teal-700 dark:text-teal-300 border border-teal-500/30 break-words max-w-full w-fit">
                        {item.term}
                      </span>
                      <span className="text-sm font-bold leading-snug break-words">{item.full}</span>
                    </div>
                    <span className="text-[10px] font-semibold text-[var(--text-muted)] shrink-0 mt-0.5">
                      {item.category}
                    </span>
                  </div>
                  {item.note && (
                    <p className="text-xs text-[var(--text-muted)] mt-1 leading-snug">{item.note}</p>
                  )}
                </div>
              );
            })
          )}
        </div>
      </aside>
    </div>
  );
}
