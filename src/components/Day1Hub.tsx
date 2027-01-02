import { useEffect, useMemo, useState } from 'react';
import {
  AlertTriangle,
  ArrowRight,
  Calculator,
  CheckCircle2,
  CheckSquare,
  ChevronDown,
  ChevronUp,
  ClipboardCheck,
  ExternalLink,
  Minus,
  PhoneCall,
  PlayCircle,
  Plus,
  RotateCcw,
  Search,
  ShieldAlert,
  Square,
  Syringe,
  X,
} from 'lucide-react';
import { useGameStore } from '@/store/useGameStore';
import type { Day1Skill } from '@/types/schema';
import { formatInlineMarkdown, getYouTubeMorpheIntentUrl, safeUrl } from '@/lib/format';

const CATEGORIES = [
  'All',
  'OT & Hygiene',
  'Tubes & Lines',
  'Sampling & Labs',
  'Wounds & OT',
  'Ward Safety & Law',
] as const;

const BMW_DOTS: Record<string, string[]> = {
  'white-red': ['#e2e8f0', '#ef4444', '#facc15'],
  'white-yellow': ['#e2e8f0', '#facc15', '#3b82f6'],
  'red-yellow': ['#ef4444', '#facc15'],
  'yellow-white': ['#facc15', '#e2e8f0', '#ef4444'],
  'yellow-red': ['#facc15', '#ef4444', '#e2e8f0'],
  yellow: ['#facc15'],
  red: ['#ef4444'],
  'all-4': ['#facc15', '#ef4444', '#e2e8f0', '#3b82f6'],
  none: [],
};

const BMW_DOT_LABELS: Record<string, string> = {
  '#facc15': 'Yellow (infectious/soiled)',
  '#ef4444': 'Red (contaminated plastic)',
  '#e2e8f0': 'White (metal sharps)',
  '#3b82f6': 'Blue (glassware/implants)',
};

const CANNULA_ROWS = [
  { g: '14G', color: '#f97316', label: 'Orange', flow: '~240 mL/min', use: 'Major trauma / MTP' },
  { g: '16G', color: '#94a3b8', label: 'Grey', flow: '~180 mL/min', use: 'Shock / Rapid resus' },
  { g: '18G', color: '#22c55e', label: 'Green', flow: '~90 mL/min', use: 'Blood / OT / Pre-op' },
  { g: '20G', color: '#ec4899', label: 'Pink', flow: '~60 mL/min', use: 'Routine adult IV' },
  { g: '22G', color: '#3b82f6', label: 'Blue', flow: '~36 mL/min', use: 'Elderly / fragile veins' },
  { g: '24G', color: '#facc15', label: 'Yellow', flow: '~20 mL/min', use: 'Pediatric / neonate' },
];

export function Day1Hub() {
  const skills = useGameStore((s) => s.day1Skills);
  const advancedLinks = useGameStore((s) => s.day1AdvancedLinks);
  const videos = useGameStore((s) => s.videos);
  const day1Log = useGameStore((s) => s.state.day1Log || {});
  const bumpDay1Log = useGameStore((s) => s.bumpDay1Log);
  const toggleDay1TrayItem = useGameStore((s) => s.toggleDay1TrayItem);
  const resetDay1Tray = useGameStore((s) => s.resetDay1Tray);
  const openModule = useGameStore((s) => s.openModule);
  const openCalc = useGameStore((s) => s.openCalc);
  const openVideoInTheater = useGameStore((s) => s.openVideoInTheater);
  const day1SkillId = useGameStore((s) => s.day1SkillId);
  const openDay1Skill = useGameStore((s) => s.openDay1Skill);
  const closeDay1Skill = useGameStore((s) => s.closeDay1Skill);

  const [cat, setCat] = useState<(typeof CATEGORIES)[number]>('All');
  const [query, setQuery] = useState('');
  const selected = useMemo(
    () => (day1SkillId ? skills.find((s) => s.id === day1SkillId) || null : null),
    [day1SkillId, skills]
  );
  const [survivalTab, setSurvivalTab] = useState<'none' | 'bmw' | 'isbar' | 'orders' | 'cannula' | 'emergency'>('none');
  const [zoomSrc, setZoomSrc] = useState<{ src: string; alt: string; caption?: string } | null>(null);

  useEffect(() => {
    if (!selected && !zoomSrc) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') {
        if (zoomSrc) setZoomSrc(null);
        else closeDay1Skill();
      }
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [selected, zoomSrc, closeDay1Skill]);

  const openSkill = (sk: Day1Skill) => openDay1Skill(sk.id);
  const closeSkill = () => {
    setZoomSrc(null);
    closeDay1Skill();
  };

  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase();
    return skills.filter((sk) => {
      if (cat !== 'All' && sk.category !== cat) return false;
      if (!q) return true;
      return (
        sk.title.toLowerCase().includes(q) ||
        sk.subtitle.toLowerCase().includes(q) ||
        sk.gaugePill.toLowerCase().includes(q) ||
        sk.steps.some((st) => st.toLowerCase().includes(q))
      );
    });
  }, [skills, cat, query]);

  const summary = useMemo(() => {
    let touched = 0;
    let obs = 0;
    let sup = 0;
    let ind = 0;
    for (const sk of skills) {
      const l = day1Log[sk.id];
      if (!l) continue;
      obs += l.observed || 0;
      sup += l.supervised || 0;
      ind += l.independent || 0;
      if ((l.observed || 0) + (l.supervised || 0) + (l.independent || 0) > 0) touched++;
    }
    return { touched, obs, sup, ind };
  }, [skills, day1Log]);

  const activeLog = selected ? day1Log[selected.id] || { observed: 0, supervised: 0, independent: 0, trayChecked: [] } : null;
  const linkedVideos = useMemo(() => {
    if (!selected) return [];
    return selected.videoIds
      .map((id) => videos.find((v) => v.id === id))
      .filter((v): v is NonNullable<typeof v> => Boolean(v));
  }, [selected, videos]);

  return (
    <div className="space-y-4 pop-in">
      {/* Hero Banner & Live Indian JR1 Logbook Summary */}
      <section className="rounded-3xl p-5 bg-gradient-to-br from-[#0c2432] via-[#102d38] to-[#113128] border border-emerald-500/35 text-white shadow-xl">
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
          <div className="space-y-1.5">
            <div className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-emerald-400/15 border border-emerald-400/35 text-emerald-200 text-[11px] font-bold">
              <Syringe className="w-3.5 h-3.5" /> Indian JR1 · Day 1 Pocket Playbook
            </div>
            <h1 className="text-xl sm:text-2xl font-black tracking-tight">
              First-Day Bedside Skills, Guides &amp; Logbook
            </h1>
            <p className="text-xs sm:text-sm text-slate-300 max-w-2xl leading-relaxed">
              Every core Indian ward procedure in one tap — IV cannula, Vacutainers, ABG, Ryle&apos;s, Male/Female Foley, injections, suturing, I&amp;D, ECG, blood checks, BVM, ISBAR, BMW bins &amp; NSI PEP — with <strong className="text-white">real photos, embedded OSCE videos, tickable trays &amp; O/S/I logbook counters</strong>.
            </p>
          </div>
          <div className="grid grid-cols-4 gap-2 shrink-0">
            <div className="rounded-2xl bg-white/10 border border-white/15 px-3 py-2 text-center">
              <div className="text-lg font-black text-emerald-300">{summary.touched}/{skills.length}</div>
              <div className="text-[10px] text-slate-300 font-semibold">Started</div>
            </div>
            <div className="rounded-2xl bg-white/10 border border-white/15 px-3 py-2 text-center">
              <div className="text-lg font-black text-sky-300">{summary.obs}</div>
              <div className="text-[10px] text-slate-300 font-semibold">Obs</div>
            </div>
            <div className="rounded-2xl bg-white/10 border border-white/15 px-3 py-2 text-center">
              <div className="text-lg font-black text-amber-300">{summary.sup}</div>
              <div className="text-[10px] text-slate-300 font-semibold">Sup</div>
            </div>
            <div className="rounded-2xl bg-white/10 border border-white/15 px-3 py-2 text-center">
              <div className="text-lg font-black text-rose-300">{summary.ind}</div>
              <div className="text-[10px] text-slate-300 font-semibold">Indep</div>
            </div>
          </div>
        </div>
      </section>

      {/* First-Day Survival Bar (Quick-Flip Pocket Cards) */}
      <section className="card-surface rounded-2xl p-3 space-y-2.5">
        <div className="flex items-center justify-between gap-2 flex-wrap">
          <div className="text-xs font-extrabold uppercase tracking-wider text-[var(--text-muted)] flex items-center gap-1.5">
            <ShieldAlert className="w-3.5 h-3.5 text-amber-400" /> First-Day Survival Bar — Tap to Flip Open
          </div>
          {survivalTab !== 'none' && (
            <button
              type="button"
              onClick={() => setSurvivalTab('none')}
              className="text-[11px] font-bold text-[var(--text-muted)] hover:text-[var(--text)] inline-flex items-center gap-1"
            >
              Hide <ChevronUp className="w-3.5 h-3.5" />
            </button>
          )}
        </div>
        <div className="flex flex-wrap gap-2 pb-0.5">
          <button
            type="button"
            onClick={openCalc}
            className="px-3 py-1.5 rounded-xl text-xs font-black border border-amber-400/60 bg-amber-500/15 text-amber-600 dark:text-amber-300 whitespace-nowrap shrink-0 inline-flex items-center gap-1.5 hover:bg-amber-500/25"
          >
            <Calculator className="w-3.5 h-3.5" /> Calculators
          </button>
          {([
            ['bmw', 'India BMW 4-Bins', 'border-amber-400/50 text-amber-500 dark:text-amber-300'],
            ['cannula', 'IV Cannula Colors', 'border-emerald-400/50 text-emerald-600 dark:text-emerald-300'],
            ['isbar', 'ISBAR 3 AM Call', 'border-sky-400/50 text-sky-600 dark:text-sky-300'],
            ['orders', 'Admission Orders', 'border-indigo-400/50 text-indigo-600 dark:text-indigo-300'],
            ['emergency', 'PEP / 15400 / MLC', 'border-rose-400/50 text-rose-600 dark:text-rose-300'],
          ] as const).map(([key, label, cls]) => {
            const active = survivalTab === key;
            return (
              <button
                key={key}
                type="button"
                onClick={() => setSurvivalTab(active ? 'none' : key)}
                className={`px-3 py-1.5 rounded-xl text-xs font-bold border whitespace-nowrap shrink-0 inline-flex items-center gap-1 transition-all ${
                  active ? 'bg-[var(--accent)] text-white dark:text-slate-950 border-[var(--accent)]' : `bg-[var(--bg-subtle)] ${cls}`
                }`}
              >
                {label}
                {active ? <ChevronUp className="w-3 h-3" /> : <ChevronDown className="w-3 h-3" />}
              </button>
            );
          })}
        </div>

        {/* Flip Card Content */}
        {survivalTab === 'bmw' && (
          <div className="rounded-xl p-3 bg-[var(--bg-subtle)] border border-[var(--border)] space-y-2.5 pop-in">
            <div className="text-xs font-extrabold">India Biomedical Waste (BMW 2016/2026) — 4-Bin Quick Chart</div>
            <div className="grid grid-cols-2 sm:grid-cols-4 gap-2" role="region" aria-label="India BMW 2016 4-bin segregation chart">
              <div className="rounded-xl p-2.5 bg-yellow-600 text-white space-y-1">
                <div className="text-xs font-black tracking-wide text-center">YELLOW</div>
                <ul className="text-[11px] leading-snug text-yellow-50 font-semibold space-y-0.5 text-center">
                  <li>Anatomical waste</li>
                  <li>Soiled cotton / gauze</li>
                  <li>Blood bags &amp; BT sets</li>
                  <li>Expired medicines</li>
                </ul>
                <div className="text-[9.5px] font-bold text-yellow-200 text-center pt-1 border-t border-yellow-400/40">
                  Incineration / Deep burial
                </div>
              </div>
              <div className="rounded-xl p-2.5 bg-red-600 text-white space-y-1">
                <div className="text-xs font-black tracking-wide text-center">RED</div>
                <ul className="text-[11px] leading-snug text-red-50 font-semibold space-y-0.5 text-center">
                  <li>Recyclable plastics</li>
                  <li>IV sets, tubing, gloves</li>
                  <li>Syringes (NO needle)</li>
                  <li>Foley, Ryle&apos;s, urobags</li>
                </ul>
                <div className="text-[9.5px] font-bold text-red-200 text-center pt-1 border-t border-red-400/40">
                  Autoclave + Shred
                </div>
              </div>
              <div className="rounded-xl p-2.5 bg-slate-200 text-slate-900 border border-slate-500 space-y-1">
                <div className="text-xs font-black tracking-wide text-center">WHITE (SHARPS)</div>
                <ul className="text-[11px] leading-snug text-slate-800 font-semibold space-y-0.5 text-center">
                  <li>Puncture-proof bin</li>
                  <li>Needles &amp; stylets</li>
                  <li>Scalpels &amp; blades</li>
                  <li>Suture needles</li>
                </ul>
                <div className="text-[9.5px] font-bold text-slate-700 text-center pt-1 border-t border-slate-400/60">
                  Metal sharps only!
                </div>
              </div>
              <div className="rounded-xl p-2.5 bg-blue-600 text-white space-y-1">
                <div className="text-xs font-black tracking-wide text-center">BLUE (GLASS)</div>
                <ul className="text-[11px] leading-snug text-blue-50 font-semibold space-y-0.5 text-center">
                  <li>Broken glassware</li>
                  <li>Ampoules &amp; vials</li>
                  <li>Glass slides</li>
                  <li>Metallic body implants</li>
                </ul>
                <div className="text-[9.5px] font-bold text-blue-200 text-center pt-1 border-t border-blue-400/40">
                  Disinfect + Recycle
                </div>
              </div>
            </div>
          </div>
        )}

        {survivalTab === 'cannula' && (
          <div className="rounded-xl p-3 bg-[var(--bg-subtle)] border border-[var(--border)] space-y-2 pop-in">
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2">
              {CANNULA_ROWS.map((r) => (
                <div key={r.g} className="flex items-center gap-2.5 p-2 rounded-lg bg-[var(--bg-elevated)] border border-[var(--border)]">
                  <span className="w-8 h-8 rounded-lg flex items-center justify-center text-[11px] font-black text-slate-950 shrink-0" style={{ backgroundColor: r.color }}>
                    {r.g}
                  </span>
                  <div className="min-w-0">
                    <div className="text-xs font-extrabold leading-tight">{r.label} · <span className="font-mono text-[var(--text-muted)]">{r.flow}</span></div>
                    <div className="text-[11px] text-[var(--text-muted)] truncate">{r.use}</div>
                  </div>
                </div>
              ))}
            </div>
            <p className="text-[10px] text-[var(--text-muted)]">
              Approximate gravity flow rates — exact mL/min varies by manufacturer &amp; catheter length (check your ward packaging).
            </p>
          </div>
        )}

        {survivalTab === 'isbar' && (
          <div className="rounded-xl p-3 bg-[var(--bg-subtle)] border border-[var(--border)] space-y-1.5 text-xs pop-in">
            <div><strong className="text-sky-400">I — Identify:</strong> &ldquo;Sir/Ma&apos;am, I&apos;m Dr. [Name], JR1 Surgery, calling about [Patient, Age/Sex], Bed [#], Ward [#].&rdquo;</div>
            <div><strong className="text-sky-400">S — Situation:</strong> 1-line problem + <strong>fresh vitals</strong> (BP, HR, RR, SpO2, Temp, GCS, UOP).</div>
            <div><strong className="text-sky-400">B — Background:</strong> Diagnosis / POD #, operation done, relevant comorbidities, allergies, active drugs/fluids.</div>
            <div><strong className="text-sky-400">A — Assessment:</strong> &ldquo;I suspect [e.g., post-op bleed / sepsis / urinary retention] because [key finding/lab].&rdquo;</div>
            <div><strong className="text-sky-400">R — Recommendation:</strong> &ldquo;I&apos;ve started [O2 / bolus / cultures]. Can I order [CT/ABG/PRBC] and can you review within [X] min?&rdquo;</div>
          </div>
        )}

        {survivalTab === 'orders' && (
          <div className="rounded-xl p-3 bg-[var(--bg-subtle)] border border-[var(--border)] grid grid-cols-1 sm:grid-cols-2 gap-1.5 text-xs pop-in">
            <div><strong>1. Diagnosis &amp; Unit</strong> + Code/MLC status</div>
            <div><strong>2. Diet:</strong> NPO (with midnight/Ryle&apos;s note) or soft/oral</div>
            <div><strong>3. IV Fluids:</strong> RL / NS exact mL/hr + electrolytes</div>
            <div><strong>4. Antibiotics:</strong> Send cultures FIRST if sepsis!</div>
            <div><strong>5. Analgesia &amp; Antiemetic:</strong> Check renal/GI risk</div>
            <div><strong>6. Prophylaxis:</strong> PPI (stress ulcer) + DVT/LMWH check</div>
            <div><strong>7. Monitoring:</strong> Hourly vitals + Strict I/O + UOP ≥0.5 mL/kg/hr</div>
            <div><strong>8. Triggers:</strong> &ldquo;Call JR1 if HR&gt;110, SBP&lt;90, SpO2&lt;92, UOP&lt;30/hr&rdquo;</div>
          </div>
        )}

        {survivalTab === 'emergency' && (
          <div className="rounded-xl p-3 bg-[var(--bg-subtle)] border border-rose-500/35 grid grid-cols-1 sm:grid-cols-3 gap-2 text-xs pop-in">
            <div className="p-2 rounded-lg bg-[var(--bg-elevated)] border border-[var(--border)]">
              <div className="font-black text-rose-400">Needle-Stick Injury (NSI)</div>
              <div className="text-[var(--text-muted)] mt-0.5">Wash soap + water (DO NOT squeeze!). Report STAT. <strong>HIV PEP = TLD × 28d</strong> ideally ≤2 hr, strictly ≤72 hr.</div>
            </div>
            <div className="p-2 rounded-lg bg-[var(--bg-elevated)] border border-[var(--border)]">
              <div className="font-black text-amber-400 flex items-center gap-1"><PhoneCall className="w-3.5 h-3.5" /> Snakebite (NAP-SE)</div>
              <div className="text-[var(--text-muted)] mt-0.5">Helpline <strong>15400</strong> · Do <strong>20WBCT</strong> in clean, dry glass tube · Check ASV anaphylaxis readiness!</div>
            </div>
            <div className="p-2 rounded-lg bg-[var(--bg-elevated)] border border-[var(--border)]">
              <div className="font-black text-emerald-400">MLC / BNS Sec 30</div>
              <div className="text-[var(--text-muted)] mt-0.5"><strong>Resuscitate FIRST</strong> — never delay emergency care for FIR, fees, or police arrival!</div>
            </div>
          </div>
        )}
      </section>

      {/* Filter Chips + Search */}
      <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-2">
        <div className="flex flex-wrap gap-1.5">
          {CATEGORIES.map((c) => {
            const active = cat === c;
            const count = c === 'All' ? skills.length : skills.filter((s) => s.category === c).length;
            return (
              <button
                key={c}
                type="button"
                onClick={() => setCat(c)}
                className={`px-2.5 sm:px-3 py-1.5 rounded-full text-xs font-bold border whitespace-nowrap shrink-0 transition-all ${
                  active
                    ? 'bg-emerald-500 text-slate-950 border-emerald-500 shadow-sm'
                    : 'bg-[var(--bg-elevated)] border-[var(--border)] text-[var(--text-muted)] hover:border-emerald-400/60'
                }`}
              >
                {c} ({count})
              </button>
            );
          })}
        </div>
        <div className="relative sm:w-64">
          <Search className="w-4 h-4 text-[var(--text-muted)] absolute left-3 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Search IV, Foley, ABG, ECG..."
            className="w-full pl-9 pr-8 py-1.5 rounded-xl bg-[var(--bg-elevated)] border border-[var(--border)] text-xs focus:outline-none focus:ring-2 focus:ring-emerald-400"
          />
          {query && (
            <button
              type="button"
              onClick={() => setQuery('')}
              className="absolute right-2.5 top-1/2 -translate-y-1/2 text-[var(--text-muted)]"
              aria-label="Clear search"
            >
              <X className="w-3.5 h-3.5" />
            </button>
          )}
        </div>
      </div>

      {/* 14 Skill Cards Grid */}
      {filtered.length === 0 ? (
        <div className="card-surface rounded-2xl p-8 text-center text-sm text-[var(--text-muted)]">
          No Day-1 skills matching &ldquo;{query}&rdquo;{cat !== 'All' ? ` in ${cat}` : ''}.
        </div>
      ) : (
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
        {filtered.map((sk) => {
          const log = day1Log[sk.id] || { observed: 0, supervised: 0, independent: 0, trayChecked: [] };
          const totalDone = log.observed + log.supervised + log.independent;
          const targetTotal = sk.targets.observed + sk.targets.supervised + sk.targets.independent;
          const pct = Math.min(100, Math.round((totalDone / Math.max(1, targetTotal)) * 100));
          const dots = BMW_DOTS[sk.bmwBin] || [];
          const cover = sk.media[0];
          const safeCoverSrc = cover ? safeUrl(cover.src) : null;
          const doneIndependent = log.independent >= sk.targets.independent;

          return (
            <button
              key={sk.id}
              type="button"
              onClick={() => openSkill(sk)}
              className="card-surface rounded-2xl overflow-hidden text-left hover:border-emerald-400/70 transition-all group flex flex-col"
            >
              {cover && safeCoverSrc && (
                <div className="relative h-36 bg-slate-900/90 overflow-hidden">
                  <img
                    src={safeCoverSrc}
                    alt={cover.alt}
                    loading="lazy"
                    className="w-full h-full object-contain p-1 group-hover:scale-[1.03] transition-transform"
                  />
                  <span className="absolute top-2 left-2 px-2 py-0.5 rounded-md bg-slate-950/80 text-white text-[10px] font-black font-mono border border-white/15">
                    #{sk.order}
                  </span>
                  <span className="absolute top-2 right-2 px-2 py-0.5 rounded-md bg-slate-950/80 text-emerald-300 text-[10px] font-bold border border-emerald-500/35">
                    {sk.videoIds.length} video{sk.videoIds.length === 1 ? '' : 's'}
                  </span>
                </div>
              )}
              <div className="p-3.5 space-y-2 flex-1 flex flex-col">
                <div className="flex items-start justify-between gap-2">
                  <div>
                    <div className="text-[10px] font-bold text-[var(--text-muted)] uppercase tracking-wide">{sk.tier}</div>
                    <h3 className="font-extrabold text-sm leading-snug group-hover:text-emerald-400 transition-colors">
                      {sk.title}
                    </h3>
                  </div>
                  {doneIndependent && <CheckCircle2 className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />}
                </div>
                <p className="text-xs text-[var(--text-muted)] leading-snug flex-1">{sk.subtitle}</p>
                <div className="text-[10px] font-mono font-bold px-2 py-1 rounded-lg bg-[var(--bg-subtle)] border border-[var(--border)] text-teal-600 dark:text-teal-300 truncate">
                  {sk.gaugePill}
                </div>
                {/* Logbook mini-bar */}
                <div className="pt-1 space-y-1">
                  <div className="flex items-center justify-between text-[10px] font-mono">
                    <span className="text-[var(--text-muted)]">
                      O:{log.observed}/{sk.targets.observed} · S:{log.supervised}/{sk.targets.supervised} · I:{log.independent}/{sk.targets.independent}
                    </span>
                    <span className="flex items-center gap-1" title="BMW disposal bins">
                      {dots.map((hex, i) => (
                        <span
                          key={i}
                          className="w-2.5 h-2.5 rounded-full border border-black/30"
                          style={{ backgroundColor: hex }}
                          aria-label={BMW_DOT_LABELS[hex] || 'BMW bin'}
                          title={BMW_DOT_LABELS[hex] || 'BMW bin'}
                        />
                      ))}
                    </span>
                  </div>
                  <div className="h-1.5 rounded-full bg-black/15 dark:bg-white/10 overflow-hidden">
                    <div className="h-full bg-gradient-to-r from-emerald-500 to-sky-400 transition-all" style={{ width: `${pct}%` }} />
                  </div>
                </div>
              </div>
            </button>
          );
        })}
      </div>
      )}

      {/* Week 2+ / Advanced Skills Footer */}
      <section className="card-surface rounded-2xl p-4 space-y-2.5">
        <div className="text-xs font-extrabold uppercase tracking-wider text-[var(--text-muted)] flex items-center gap-1.5">
          <ClipboardCheck className="w-4 h-4 text-sky-400" /> Week 2+ / Advanced Ward &amp; Emergency Skills (Already in App)
        </div>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-5 gap-2">
          {advancedLinks.map((adv) => (
            <div key={adv.title} className="rounded-xl p-2.5 bg-[var(--bg-subtle)] border border-[var(--border)] flex flex-col gap-1.5">
              <span className="text-[9px] font-black uppercase tracking-wide text-sky-500 dark:text-sky-300">{adv.tag}</span>
              <div className="text-xs font-bold leading-snug flex-1">{adv.title}</div>
              <div className="flex gap-1.5 pt-0.5">
                <button
                  type="button"
                  onClick={() => openModule(adv.moduleId)}
                  className="flex-1 px-2 py-1 rounded-lg bg-[var(--bg-elevated)] border border-[var(--border)] text-[10px] font-bold hover:border-sky-400"
                >
                  Guide
                </button>
                <button
                  type="button"
                  onClick={() => openVideoInTheater(adv.videoId)}
                  className="px-2 py-1 rounded-lg bg-orange-500/15 border border-orange-500/35 text-orange-500 dark:text-orange-300 text-[10px] font-bold hover:bg-orange-500/25"
                >
                  Video
                </button>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* Full Skill Playbook Sheet Modal */}
      {selected && activeLog && (
        <div
          className="fixed inset-0 z-[85] bg-black/70 backdrop-blur-xs flex items-end sm:items-center justify-center sm:p-4"
          onClick={closeSkill}
        >
          <div
            className="w-full max-w-3xl max-h-[92vh] card-surface rounded-t-3xl sm:rounded-3xl flex flex-col overflow-hidden border border-[var(--border)] pop-in"
            onClick={(e) => e.stopPropagation()}
            role="dialog"
            aria-label={selected.title}
          >
            {/* Sheet Header */}
            <div className="p-4 border-b border-[var(--border)] flex items-start justify-between gap-3">
              <div className="min-w-0">
                <div className="flex items-center gap-2 flex-wrap">
                  <span className="px-2 py-0.5 rounded-md bg-emerald-500/15 border border-emerald-500/40 text-emerald-600 dark:text-emerald-300 text-[10px] font-black font-mono">
                    #{selected.order} · {selected.category}
                  </span>
                  <span className="text-[11px] font-bold text-[var(--text-muted)]">{selected.tier}</span>
                </div>
                <h2 className="text-lg sm:text-xl font-black mt-1 leading-tight">{selected.title}</h2>
                <p className="text-xs font-mono text-teal-600 dark:text-teal-300 mt-0.5">{selected.gaugePill}</p>
              </div>
              <button
                type="button"
                onClick={closeSkill}
                className="p-2 rounded-xl hover:bg-[var(--bg-subtle)] shrink-0"
                aria-label="Close skill guide"
              >
                <X className="w-5 h-5" />
              </button>
            </div>

            {/* Scrollable Playbook Body */}
            <div className="flex-1 overflow-y-auto p-4 space-y-4">
              {/* Real-Life Indian JR1 Logbook Counters */}
              <div className="rounded-2xl p-3 bg-gradient-to-r from-emerald-500/10 via-sky-500/10 to-amber-500/10 border border-emerald-500/35">
                <div className="text-[11px] font-extrabold uppercase tracking-wider text-emerald-600 dark:text-emerald-300 mb-2">
                  Real-Life JR1 Logbook (Auto-synced &amp; awards XP!)
                </div>
                <div className="grid grid-cols-3 gap-2">
                  {([
                    ['observed', 'Observed', '+10 XP', selected.targets.observed, 'text-sky-400'],
                    ['supervised', 'Supervised', '+15 XP', selected.targets.supervised, 'text-amber-400'],
                    ['independent', 'Independent', '+20 XP', selected.targets.independent, 'text-emerald-400'],
                  ] as const).map(([field, label, xpTxt, target, col]) => {
                    const val = activeLog[field] || 0;
                    return (
                      <div key={field} className="rounded-xl p-2 bg-[var(--bg-elevated)] border border-[var(--border)] text-center space-y-1">
                        <div className="text-[10px] font-bold text-[var(--text-muted)]">{label} <span className="opacity-70">({xpTxt})</span></div>
                        <div className={`text-lg font-black font-mono ${col}`}>{val}<span className="text-xs text-[var(--text-muted)]">/{target}</span></div>
                        <div className="flex items-center justify-center gap-1.5">
                          <button
                            type="button"
                            onClick={() => bumpDay1Log(selected.id, field, -1)}
                            disabled={val === 0}
                            className="w-7 h-7 rounded-lg bg-[var(--bg-subtle)] border border-[var(--border)] flex items-center justify-center disabled:opacity-35"
                            aria-label={`Decrease ${label}`}
                          >
                            <Minus className="w-3.5 h-3.5" />
                          </button>
                          <button
                            type="button"
                            onClick={() => bumpDay1Log(selected.id, field, 1)}
                            className="w-7 h-7 rounded-lg bg-emerald-500 text-slate-950 font-black flex items-center justify-center hover:opacity-90"
                            aria-label={`Log ${label}`}
                          >
                            <Plus className="w-3.5 h-3.5" />
                          </button>
                        </div>
                      </div>
                    );
                  })}
                </div>
              </div>

              {/* Photo / Diagram Gallery */}
              {selected.media.length > 0 && (
                <div className={`grid gap-2.5 ${selected.media.length > 1 ? 'grid-cols-1 sm:grid-cols-2' : 'grid-cols-1'}`}>
                  {selected.media.map((md) => {
                    const imgHref = safeUrl(md.src);
                    if (!imgHref) return null;
                    return (
                    <figure key={md.src} className="rounded-2xl overflow-hidden bg-[var(--bg-subtle)] border border-[var(--border)]">
                      <button
                        type="button"
                        onClick={() => setZoomSrc({ src: imgHref, alt: md.alt, caption: md.caption })}
                        className="w-full bg-slate-950/90 flex items-center justify-center cursor-zoom-in"
                      >
                        <img src={imgHref} alt={md.alt} className="max-h-64 w-full object-contain p-1.5" />
                      </button>
                      <figcaption className="p-2.5 text-[11px] leading-snug space-y-1">
                        {md.caption && (
                          <div className="font-semibold" dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(md.caption) }} />
                        )}
                        <div className="text-[10px] text-[var(--text-muted)] flex flex-wrap items-center gap-x-2">
                          <span>{md.sourceName}</span>
                          {md.license && <span>· {md.license}</span>}
                          {safeUrl(md.attributionUrl) && (
                            <a href={safeUrl(md.attributionUrl)!} target="_blank" rel="noreferrer" className="text-sky-400 hover:underline inline-flex items-center gap-0.5">
                              Source <ExternalLink className="w-2.5 h-2.5" />
                            </a>
                          )}
                        </div>
                      </figcaption>
                    </figure>
                    );
                  })}
                </div>
              )}

              {/* Before You Touch (Red Flags) */}
              <div className="rounded-2xl p-3.5 bg-rose-500/10 border border-rose-500/35 space-y-1.5">
                <div className="text-xs font-black text-rose-500 dark:text-rose-300 uppercase flex items-center gap-1.5">
                  <AlertTriangle className="w-4 h-4" /> Before You Touch (Red Flags &amp; Consent)
                </div>
                <ul className="space-y-1 text-xs leading-relaxed list-disc pl-4">
                  {selected.beforeYouTouch.map((b, i) => (
                    <li key={i} dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(b) }} />
                  ))}
                </ul>
              </div>

              {/* Tickable Ward Tray Checklist */}
              <div className="rounded-2xl p-3.5 bg-[var(--bg-subtle)] border border-[var(--border)] space-y-2">
                <div className="flex items-center justify-between">
                  <div className="text-xs font-black uppercase tracking-wide flex items-center gap-1.5">
                    <CheckSquare className="w-4 h-4 text-teal-400" /> Ward Tray Checklist ({activeLog.trayChecked.length}/{selected.tray.length})
                  </div>
                  {activeLog.trayChecked.length > 0 && (
                    <button
                      type="button"
                      onClick={() => resetDay1Tray(selected.id)}
                      className="text-[11px] font-bold text-[var(--text-muted)] hover:text-[var(--text)] inline-flex items-center gap-1"
                    >
                      <RotateCcw className="w-3 h-3" /> Reset
                    </button>
                  )}
                </div>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-1.5">
                  {selected.tray.map((item) => {
                    const checked = activeLog.trayChecked.includes(item);
                    return (
                      <button
                        key={item}
                        type="button"
                        onClick={() => toggleDay1TrayItem(selected.id, item)}
                        className={`flex items-start gap-2 p-2 rounded-xl text-left text-xs border transition-all ${
                          checked
                            ? 'bg-emerald-500/15 border-emerald-500/40 line-through text-[var(--text-muted)]'
                            : 'bg-[var(--bg-elevated)] border-[var(--border)] hover:border-teal-400/60'
                        }`}
                      >
                        {checked ? (
                          <CheckSquare className="w-4 h-4 text-emerald-400 shrink-0 mt-0.5" />
                        ) : (
                          <Square className="w-4 h-4 text-[var(--text-muted)] shrink-0 mt-0.5" />
                        )}
                        <span dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(item) }} />
                      </button>
                    );
                  })}
                </div>
              </div>

              {/* Numbered Step-by-Step Bedside Guide */}
              <div className="space-y-2">
                <div className="text-xs font-black uppercase tracking-wide">Step-by-Step Bedside Guide</div>
                <ol className="space-y-2">
                  {selected.steps.map((st, idx) => (
                    <li key={idx} className="flex items-start gap-2.5 p-2.5 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] text-xs sm:text-[13px] leading-relaxed">
                      <span className="w-6 h-6 rounded-full bg-emerald-500 text-slate-950 font-black text-xs flex items-center justify-center shrink-0 mt-0.5">
                        {idx + 1}
                      </span>
                      <span dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(st) }} />
                    </li>
                  ))}
                </ol>
              </div>

              {/* Embedded Verified OSCE Video(s) */}
              {linkedVideos.length > 0 && (
                <div className="space-y-2.5">
                  <div className="text-xs font-black uppercase tracking-wide flex items-center gap-1.5">
                    <PlayCircle className="w-4 h-4 text-orange-400" /> Verified Procedural Video{linkedVideos.length > 1 ? 's' : ''}
                  </div>
                  <div className="space-y-3">
                    {linkedVideos.map((vid) => (
                      <div key={vid.id} className="rounded-2xl overflow-hidden bg-[var(--bg-subtle)] border border-[var(--border)]">
                        {vid.youtubeId && (
                          typeof navigator !== 'undefined' && !navigator.onLine ? (
                            <div className="aspect-video bg-slate-950 flex flex-col items-center justify-center text-center p-4 text-xs text-slate-300">
                              <PlayCircle className="w-8 h-8 text-orange-400/70 mb-1" />
                              <div className="font-bold">Offline — video unavailable right now</div>
                              <div className="text-[11px] text-slate-400 mt-0.5">Open in Theater to view the offline step-by-step storyboard!</div>
                            </div>
                          ) : (
                          <div className="aspect-video bg-black">
                            <iframe
                              src={`https://www.youtube-nocookie.com/embed/${vid.youtubeId}?rel=0`}
                              title={vid.title}
                              className="w-full h-full"
                              referrerPolicy="strict-origin-when-cross-origin"
                              allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                              allowFullScreen
                              loading="lazy"
                            />
                          </div>
                          )
                        )}
                        <div className="p-2.5 space-y-2">
                          <div className="flex items-center justify-between gap-2">
                            <div className="min-w-0">
                              <div className="text-xs font-bold truncate">{vid.title}</div>
                              <div className="text-[10px] text-[var(--text-muted)]">{vid.sourceName} · {vid.durationLabel}</div>
                            </div>
                            <button
                              type="button"
                              onClick={() => {
                                setZoomSrc(null);
                                openVideoInTheater(vid.id);
                              }}
                              className="px-2.5 py-1.5 rounded-lg bg-orange-500/15 border border-orange-500/35 text-orange-500 dark:text-orange-300 text-[10px] font-bold shrink-0"
                            >
                              Theater
                            </button>
                          </div>
                          {getYouTubeMorpheIntentUrl(vid.youtubeId) && (
                            <a
                              href={getYouTubeMorpheIntentUrl(vid.youtubeId)!}
                              className="sm:hidden w-full py-2 px-3 rounded-lg bg-rose-500/15 border border-rose-500/40 text-rose-600 dark:text-rose-300 text-[11px] font-extrabold inline-flex items-center justify-center gap-1.5 active:scale-[0.99] transition-transform"
                            >
                              <ExternalLink className="w-3.5 h-3.5" /> Open in YouTube Morphe
                            </a>
                          )}
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {/* Indian Ward Pitfalls + BMW Disposal */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                <div className="rounded-2xl p-3.5 bg-amber-500/10 border border-amber-500/35 space-y-1.5">
                  <div className="text-xs font-black text-amber-500 dark:text-amber-300 uppercase">Indian Ward Pitfalls &amp; Never Do</div>
                  <ul className="space-y-1 text-xs leading-relaxed list-disc pl-4">
                    {selected.indianWardPitfalls.map((p, i) => (
                      <li key={i} dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(p) }} />
                    ))}
                  </ul>
                </div>
                <div className="rounded-2xl p-3.5 bg-[var(--bg-subtle)] border border-[var(--border)] space-y-2">
                  <div className="text-xs font-black uppercase flex items-center gap-1.5">
                    BMW Disposal (India 2016/2026)
                  </div>
                  <div className="flex items-center gap-1.5 flex-wrap">
                    {(BMW_DOTS[selected.bmwBin] || []).map((hex, i) => (
                      <span
                        key={i}
                        className="w-4 h-4 rounded-full border border-black/30"
                        style={{ backgroundColor: hex }}
                        aria-label={BMW_DOT_LABELS[hex] || 'BMW bin'}
                        title={BMW_DOT_LABELS[hex] || 'BMW bin'}
                      />
                    ))}
                  </div>
                  <p className="text-xs leading-relaxed text-[var(--text-muted)]" dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(selected.bmwNote) }} />
                </div>
              </div>
            </div>

            {/* Footer Action Bar */}
            <div className="p-3 border-t border-[var(--border)] flex items-center justify-between gap-2 bg-[var(--bg-elevated)]">
              <button
                type="button"
                onClick={closeSkill}
                className="px-4 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] text-xs font-bold"
              >
                Close
              </button>
              <button
                type="button"
                onClick={() => {
                  const modId = selected.linkedModuleId;
                  setZoomSrc(null);
                  openModule(modId);
                }}
                className="px-4 py-2 rounded-xl bg-emerald-500 text-slate-950 font-black text-xs inline-flex items-center gap-1.5 hover:opacity-90"
              >
                Practice Quiz &amp; Case <ArrowRight className="w-3.5 h-3.5" />
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Fullscreen Image Zoom */}
      {zoomSrc && (
        <div
          className="fixed inset-0 z-[100] bg-black/90 flex items-center justify-center p-4"
          onClick={() => setZoomSrc(null)}
        >
          <button
            type="button"
            onClick={() => setZoomSrc(null)}
            className="absolute top-4 right-4 p-2 rounded-full bg-white/15 text-white hover:bg-white/25"
            aria-label="Close zoom"
          >
            <X className="w-5 h-5" />
          </button>
          <div className="max-w-4xl max-h-[90vh] flex flex-col items-center gap-2" onClick={(e) => e.stopPropagation()}>
            {safeUrl(zoomSrc.src) && (
              <img src={safeUrl(zoomSrc.src)!} alt={zoomSrc.alt} className="max-h-[82vh] w-auto object-contain rounded-xl bg-white/5" />
            )}
            {zoomSrc.caption && <div className="text-xs text-slate-200 text-center max-w-2xl">{zoomSrc.caption}</div>}
          </div>
        </div>
      )}
    </div>
  );
}
