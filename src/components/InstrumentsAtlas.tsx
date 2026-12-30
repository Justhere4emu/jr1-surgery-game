import { useEffect, useMemo, useState } from 'react';
import { Eye, Lightbulb, Search, Wrench, AlertTriangle, CheckCircle2 } from 'lucide-react';
import { MediaViewer } from './MediaViewer';
import type { MediaRef } from '@/types/schema';

export interface InstrumentCard {
  id: string;
  name: string;
  aka?: string;
  category: 'Cutting & Dissecting' | 'Clamping & Holding' | 'Retractors' | 'Suturing & Closure' | 'Airway, Tubes & Access' | 'Laparoscopic & Hernia';
  howToIdentify: string;
  howToRemember: string;
  primaryUse: string;
  vivaTrap?: string;
  media: MediaRef;
}

export function InstrumentsAtlas() {
  const [items, setItems] = useState<InstrumentCard[]>([]);
  const [cat, setCat] = useState('All');
  const [query, setQuery] = useState('');
  const [hideNames, setHideNames] = useState(false);
  const [revealed, setRevealed] = useState<Record<string, boolean>>({});

  useEffect(() => {
    fetch('./data/new/instruments.json')
      .then((r) => (r.ok ? r.json() : { instruments: [] }))
      .then((d) => setItems(d.instruments || []))
      .catch(() => setItems([]));
  }, []);

  const categories = useMemo(
    () => ['All', ...Array.from(new Set(items.map((x) => x.category)))],
    [items]
  );

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    return items.filter((it) => {
      if (cat !== 'All' && it.category !== cat) return false;
      if (
        q &&
        !it.name.toLowerCase().includes(q) &&
        !(it.aka || '').toLowerCase().includes(q) &&
        !it.howToIdentify.toLowerCase().includes(q) &&
        !it.howToRemember.toLowerCase().includes(q) &&
        !it.primaryUse.toLowerCase().includes(q)
      ) {
        return false;
      }
      return true;
    });
  }, [items, cat, query]);

  return (
    <div className="space-y-4 pop-in">
      <div className="card-surface rounded-2xl p-4 space-y-3">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div>
            <h2 className="text-lg font-black flex items-center gap-2">
              <Wrench className="w-5 h-5 text-emerald-400" /> Surgical Instruments Atlas ({filtered.length})
            </h2>
            <p className="text-xs text-[var(--text-muted)]">
              Real photos + <strong>How to Identify</strong> + <strong>Memory Trick</strong> + <strong>Viva Traps</strong>. Tap any image to zoom fullscreen.
            </p>
          </div>
          <label className="inline-flex items-center gap-2 text-xs font-bold px-3 py-1.5 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] cursor-pointer">
            <input
              type="checkbox"
              checked={hideNames}
              onChange={(e) => {
                setHideNames(e.target.checked);
                setRevealed({});
              }}
              className="accent-emerald-500"
            />
            Viva Self-Test Mode (hide names)
          </label>
        </div>

        <div className="relative">
          <Search className="w-4 h-4 text-[var(--text-muted)] absolute left-3 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Search instruments (e.g. Allis, Babcock, Kocher, Mayo, Kelly, Metzenbaum)..."
            className="w-full pl-9 pr-3 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] text-sm focus:outline-none focus:ring-2 focus:ring-emerald-400"
          />
        </div>

        <div className="flex flex-wrap gap-1.5">
          {categories.map((c) => (
            <button
              key={c}
              type="button"
              onClick={() => setCat(c)}
              className={`px-3 py-1 rounded-full text-xs font-bold border ${
                cat === c
                  ? 'bg-emerald-500 text-slate-950 border-emerald-500'
                  : 'bg-[var(--bg-subtle)] border-[var(--border)] text-[var(--text-muted)]'
              }`}
            >
              {c}
            </button>
          ))}
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {filtered.map((inst) => {
          const isHidden = hideNames && !revealed[inst.id];
          return (
            <article key={inst.id} className="card-surface rounded-2xl overflow-hidden flex flex-col">
              <MediaViewer media={inst.media} className="rounded-none border-0 border-b border-[var(--border)]" />
              <div className="p-4 space-y-2.5 flex-1 flex flex-col justify-between">
                <div className="space-y-2.5">
                  <div className="flex items-start justify-between gap-2">
                    <div>
                      <span className="text-[10px] font-bold uppercase tracking-wider text-emerald-400">
                        {inst.category}
                      </span>
                      {isHidden ? (
                        <div className="mt-1">
                          <button
                            type="button"
                            onClick={() => setRevealed((r) => ({ ...r, [inst.id]: true }))}
                            className="px-3 py-1.5 rounded-lg bg-emerald-500 text-slate-950 text-xs font-black inline-flex items-center gap-1.5"
                          >
                            <Eye className="w-3.5 h-3.5" /> Reveal Name &amp; Notes
                          </button>
                        </div>
                      ) : (
                        <>
                          <h3 className="text-base font-black leading-tight">{inst.name}</h3>
                          {inst.aka && <div className="text-[11px] text-[var(--text-muted)]">Also: {inst.aka}</div>}
                        </>
                      )}
                    </div>
                    {!isHidden && hideNames && (
                      <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0 mt-1" />
                    )}
                  </div>

                  {!isHidden && (
                    <div className="space-y-2 text-xs leading-relaxed">
                      <div className="p-2.5 rounded-xl bg-sky-500/10 border border-sky-500/30">
                        <strong className="text-sky-400 uppercase text-[10px] tracking-wider block mb-0.5">
                          🔍 How to Identify
                        </strong>
                        {inst.howToIdentify}
                      </div>

                      <div className="p-2.5 rounded-xl bg-amber-500/10 border border-amber-500/30">
                        <strong className="text-amber-500 dark:text-amber-300 uppercase text-[10px] tracking-wider flex items-center gap-1 mb-0.5">
                          <Lightbulb className="w-3 h-3" /> How to Remember
                        </strong>
                        {inst.howToRemember}
                      </div>

                      <div className="p-2.5 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)]">
                        <strong className="text-[var(--text-muted)] uppercase text-[10px] tracking-wider block mb-0.5">
                          Primary Use
                        </strong>
                        {inst.primaryUse}
                      </div>

                      {inst.vivaTrap && (
                        <div className="p-2.5 rounded-xl bg-rose-500/10 border border-rose-500/30">
                          <strong className="text-rose-400 uppercase text-[10px] tracking-wider flex items-center gap-1 mb-0.5">
                            <AlertTriangle className="w-3 h-3" /> Viva Trap
                          </strong>
                          {inst.vivaTrap}
                        </div>
                      )}
                    </div>
                  )}
                </div>
              </div>
            </article>
          );
        })}
      </div>
    </div>
  );
}
