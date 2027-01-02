import { useMemo, useState } from 'react';
import {
  ArrowLeft,
  AlertTriangle,
  BookOpen,
  CheckCircle2,
  Languages,
  PlayCircle,
  ShieldCheck,
  Sparkles,
  Trophy,
} from 'lucide-react';
import type { DrillItem, ModuleDef } from '@/types/schema';
import { useGameStore } from '@/store/useGameStore';
import { findMatchingAbbreviations, formatInlineMarkdown, sanitizeSvg } from '@/lib/format';
import { getLegacyUpdateInfo } from '@/lib/legacyUpdates';
import { MediaViewer } from './MediaViewer';
import { CasePlayer } from './CasePlayer';
import { DrillRenderer } from './DrillRenderer';

type ModTab = 'briefing' | 'cases' | 'drills' | 'test' | 'videos';

export function ModuleView({ mod, onBack }: { mod: ModuleDef; onBack: () => void }) {
  const progress = useGameStore((s) => s.state.progress);
  const videos = useGameStore((s) => s.videos);
  const customVideos = useGameStore((s) => s.state.customVideos);
  const abbrs = useGameStore((s) => s.abbreviations);
  const openLegend = useGameStore((s) => s.openLegend);
  const markBriefingRead = useGameStore((s) => s.markBriefingRead);
  const recordDrillResult = useGameStore((s) => s.recordDrillResult);
  const recordModuleCleared = useGameStore((s) => s.recordModuleCleared);
  const openVideoInTheater = useGameStore((s) => s.openVideoInTheater);

  const [tab, setModTab] = useState<ModTab>('briefing');
  const [drillFilter, setDrillFilter] = useState<string>('all');
  const [drillIdx, setDrillIdx] = useState(0);
  const [activeCaseIdx, setActiveCaseIdx] = useState(0);

  // Clearance test state
  const [testStarted, setTestStarted] = useState(false);
  const [testIdx, setTestIdx] = useState(0);
  const [testCorrect, setTestCorrect] = useState(0);
  const [testFinished, setTestFinished] = useState(false);
  const [mixedTest, setMixedTest] = useState(true);

  const allModuleDrills = useMemo(
    () => (mod.drills || []).filter((d) => !d.deprecated),
    [mod.drills]
  );

  const practicePool = useMemo(() => {
    const nonTest = allModuleDrills.filter((d) => !d.testOnly);
    const base = nonTest.length > 0 ? nonTest : allModuleDrills;
    return drillFilter === 'all' ? base : base.filter((d) => d.type === drillFilter);
  }, [allModuleDrills, drillFilter]);

  const drillTypes = useMemo(() => {
    const types = Array.from(new Set(allModuleDrills.map((d) => d.type)));
    return ['all', ...types];
  }, [allModuleDrills]);

  const testPool: DrillItem[] = useMemo(() => {
    const nonMcq = allModuleDrills.filter((d) => d.type !== 'mcq' && d.type !== 'flashcard');
    const mcqs = allModuleDrills.filter((d) => d.type === 'mcq');
    const curated =
      mod.testPoolIds && mod.testPoolIds.length > 0
        ? mod.testPoolIds
            .map((id) => allModuleDrills.find((d) => d.id === id))
            .filter((x): x is DrillItem => Boolean(x))
        : [];
    if (mixedTest) {
      const usedIds = new Set(curated.map((d) => d.id));
      const base = [
        ...curated,
        ...mcqs.filter((d) => !usedIds.has(d.id)).slice(0, Math.max(0, 8 - curated.length)),
      ];
      const baseIds = new Set(base.map((d) => d.id));
      const extras = nonMcq.filter((d) => !baseIds.has(d.id)).slice(0, Math.max(0, 12 - base.length));
      const combined = [...base, ...extras].slice(0, 12);
      return combined.length > 0 ? combined : allModuleDrills.slice(0, 12);
    }
    const pooled = curated.length > 0 ? curated : mcqs.length > 0 ? mcqs : nonMcq.length > 0 ? nonMcq : allModuleDrills;
    return pooled.slice(0, 12);
  }, [allModuleDrills, mod.testPoolIds, mixedTest]);

  const linkedVideos = useMemo(
    () => [...customVideos, ...videos].filter((v) => v.moduleIds.includes(mod.id)),
    [videos, customVideos, mod.id]
  );

  const modAbbrs = useMemo(() => {
    const combined = [
      mod.title,
      ...(mod.briefing || []).map((b) => `${b.title} ${b.body || ''}`),
      ...(mod.cheatCard || []),
    ].join(' ');
    return findMatchingAbbreviations(combined, abbrs);
  }, [mod, abbrs]);

  const legacyUpdate = useMemo(() => getLegacyUpdateInfo(mod, videos), [mod, videos]);

  const finishTest = (finalScore: number) => {
    const pct = testPool.length > 0 ? Math.round((finalScore / testPool.length) * 100) : 0;
    setTestFinished(true);
    recordModuleCleared(mod.id, pct);
  };

  return (
    <div className="max-w-4xl mx-auto space-y-4 pop-in">
      {/* Header */}
      <div className="card-surface rounded-2xl p-4 sm:p-5 space-y-3">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <button
            type="button"
            onClick={onBack}
            className="text-xs font-bold text-[var(--accent)] inline-flex items-center gap-1 hover:underline"
          >
            <ArrowLeft className="w-4 h-4" /> Back to Syllabus
          </button>
          <div className="flex flex-wrap items-center gap-1.5">
            <span className="px-2 py-0.5 rounded-md text-[10px] font-black bg-[var(--accent-soft)] text-[var(--accent)]">
              {mod.priority}
            </span>
            {mod.origin === 'new' ? (
              <span className="px-2 py-0.5 rounded-md text-[10px] font-bold bg-emerald-500/15 text-emerald-400 inline-flex items-center gap-0.5">
                <Sparkles className="w-3 h-3" /> NEW
              </span>
            ) : (
              <>
                <span className="px-2 py-0.5 rounded-md text-[10px] font-semibold bg-[var(--bg-subtle)] text-[var(--text-muted)]">
                  Existing Classic
                </span>
                {legacyUpdate && (
                  <span
                    title={legacyUpdate.summary}
                    className="px-2 py-0.5 rounded-md text-[10px] font-bold bg-amber-500/15 text-amber-600 dark:text-amber-300 border border-amber-500/30"
                  >
                    Updated ({legacyUpdate.summary.replace('Updated beyond old app: ', '')})
                  </span>
                )}
              </>
            )}
            {progress[mod.id]?.cleared && (
              <span className="px-2 py-0.5 rounded-md text-[10px] font-bold bg-emerald-500/20 text-emerald-400 inline-flex items-center gap-0.5">
                <CheckCircle2 className="w-3 h-3" /> Cleared
              </span>
            )}
          </div>
        </div>

        <div>
          <h1 className="text-xl sm:text-2xl font-black leading-tight">{mod.title}</h1>
          <p className="text-xs text-[var(--text-muted)] mt-0.5">
            {mod.subject || mod.wing} {mod.estMinutes ? `· ~${mod.estMinutes} min` : ''}
          </p>
        </div>

        {modAbbrs.length > 0 && (
          <div className="flex flex-wrap items-center gap-1.5 pt-1">
            <span className="text-[10px] font-bold uppercase tracking-wider text-[var(--text-muted)] inline-flex items-center gap-1">
              <BookOpen className="w-3 h-3" /> Short Forms:
            </span>
            {modAbbrs.slice(0, 8).map((a) => (
              <button
                key={a.term}
                type="button"
                onClick={() => openLegend(a.term)}
                title={a.full}
                className="px-2 py-0.5 rounded-md text-[10px] font-mono font-bold bg-[var(--bg-subtle)] border border-[var(--border)] hover:border-[var(--accent)] text-[var(--accent)]"
              >
                {a.term}
              </button>
            ))}
          </div>
        )}

        {/* Section Tabs */}
        <div className="flex flex-wrap gap-1.5 pt-1">
          {([
            ['briefing', `Briefing (${mod.briefing.length})`],
            ['cases', `Cases (${mod.cases.length})`],
            ['drills', `Drills (${allModuleDrills.length})`],
            ['test', `Clearance Test (${testPool.length})`],
            ...(linkedVideos.length > 0 ? [['videos', `Videos (${linkedVideos.length})`]] : []),
          ] as [ModTab, string][]).map(([id, label]) => (
            <button
              key={id}
              type="button"
              onClick={() => setModTab(id)}
              className={`px-3 py-1.5 rounded-xl text-xs font-bold border whitespace-nowrap ${
                tab === id
                  ? 'bg-[var(--accent)] text-white dark:text-slate-950 border-[var(--accent)]'
                  : 'bg-[var(--bg-subtle)] border-[var(--border)] text-[var(--text-muted)]'
              }`}
            >
              {label}
            </button>
          ))}
        </div>
      </div>

      {/* ============= BRIEFING ============= */}
      {tab === 'briefing' && (
        <div className="space-y-4">
          {mod.briefing.map((bc) => {
            const isRead = Boolean(progress[bc.id]?.read);
            const svgHtml = bc.svgId && mod.svgLibrary?.[bc.svgId] ? sanitizeSvg(mod.svgLibrary[bc.svgId]) : '';
            return (
              <article key={bc.id} className="card-surface rounded-2xl p-4 sm:p-5 space-y-3">
                <div className="flex flex-wrap items-start justify-between gap-2">
                  <h2 className="text-base sm:text-lg font-extrabold">{bc.title}</h2>
                  <button
                    type="button"
                    onClick={() => markBriefingRead(bc.id, mod.id)}
                    className={`px-3 py-1 rounded-full text-xs font-bold border inline-flex items-center gap-1 ${
                      isRead
                        ? 'bg-emerald-500/15 border-emerald-500/40 text-emerald-400'
                        : 'bg-[var(--bg-subtle)] border-[var(--border)] hover:border-emerald-400'
                    }`}
                  >
                    <CheckCircle2 className="w-3.5 h-3.5" /> {isRead ? 'Read ✓' : 'Mark Read (+15 XP)'}
                  </button>
                </div>

                {bc.body && (
                  <div
                    className="text-sm leading-relaxed space-y-2"
                    dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(bc.body) }}
                  />
                )}

                {bc.media?.map((m, idx) => (
                  <MediaViewer key={idx} media={m} />
                ))}

                {svgHtml && (
                  <div className="rounded-xl p-3 bg-[#09121d] border border-[var(--border)] overflow-x-auto flex justify-center">
                    <div className="max-w-md w-full" dangerouslySetInnerHTML={{ __html: svgHtml }} />
                  </div>
                )}

                {bc.table?.headers && bc.table?.rows && (
                  <div className="overflow-x-auto rounded-xl border border-[var(--border)]">
                    <table className="w-full text-xs sm:text-sm">
                      <thead className="bg-[var(--bg-subtle)]">
                        <tr>
                          {bc.table.headers.map((h, i) => (
                            <th key={i} className="text-left p-2.5 font-bold border-b border-[var(--border)]">
                              {h}
                            </th>
                          ))}
                        </tr>
                      </thead>
                      <tbody>
                        {bc.table.rows.map((row, ri) => (
                          <tr key={ri} className="border-b border-[var(--border)]/60 last:border-0">
                            {row.map((cell, ci) => (
                              <td
                                key={ci}
                                className="p-2.5 align-top leading-snug"
                                dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(cell) }}
                              />
                            ))}
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                )}

                {bc.checklist && (
                  <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                    {Object.entries(bc.checklist).map(([key, items]) =>
                      Array.isArray(items) && items.length > 0 ? (
                        <div key={key} className="rounded-xl p-3 bg-[var(--bg-subtle)] border border-[var(--border)]">
                          <div className="text-[11px] font-bold uppercase tracking-wider text-[var(--accent)] mb-1">
                            {key.replace(/([A-Z])/g, ' $1')}
                          </div>
                          <ul className="list-disc pl-4 space-y-1 text-xs leading-snug">
                            {items.map((it, i) => (
                              <li key={i} dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(it) }} />
                            ))}
                          </ul>
                        </div>
                      ) : null
                    )}
                  </div>
                )}

                {bc.qualifiers && (
                  <div className="p-2.5 rounded-xl bg-sky-500/10 border border-sky-500/25 text-xs leading-snug">
                    <strong className="text-sky-400">Clinical Caveat / Qualifier: </strong>
                    {Array.isArray(bc.qualifiers) ? (
                      <ul className="list-disc pl-4 mt-1 space-y-0.5">
                        {bc.qualifiers.map((q, qi) => (
                          <li key={qi} dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(q) }} />
                        ))}
                      </ul>
                    ) : (
                      <span dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(bc.qualifiers) }} />
                    )}
                  </div>
                )}

                {bc.seniorTrap && (
                  <div className="p-3 rounded-xl bg-amber-500/10 border border-amber-500/35 text-xs sm:text-sm">
                    <strong className="text-amber-500 dark:text-amber-300">Senior Reg Trap: </strong>
                    <span dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(bc.seniorTrap) }} />
                  </div>
                )}

                {bc.sources && bc.sources.length > 0 && (
                  <div className="flex flex-wrap gap-1.5 pt-2 border-t border-[var(--border)]">
                    {bc.sources.map((s, i) => (
                      <span
                        key={i}
                        className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-full text-[11px] border ${
                          s.verified
                            ? 'bg-emerald-500/10 text-emerald-500 dark:text-emerald-300 border-emerald-500/30'
                            : 'bg-amber-500/10 text-amber-600 dark:text-amber-300 border-amber-500/30'
                        }`}
                      >
                        {s.verified ? <ShieldCheck className="w-3 h-3" /> : <AlertTriangle className="w-3 h-3" />}
                        {s.citation}
                      </span>
                    ))}
                  </div>
                )}
              </article>
            );
          })}

          {mod.cheatCard && mod.cheatCard.length > 0 && (
            <div className="card-surface rounded-2xl p-4 space-y-2 border-sky-500/30">
              <div className="text-xs font-extrabold uppercase tracking-wider text-sky-400">Pocket Cheat Card</div>
              <ul className="list-disc pl-5 space-y-1 text-sm">
                {mod.cheatCard.map((c, i) => (
                  <li key={i} dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(c) }} />
                ))}
              </ul>
            </div>
          )}

          {mod.phrases && mod.phrases.length > 0 && (
            <div className="card-surface rounded-2xl p-4 space-y-2.5">
              <div className="text-xs font-extrabold uppercase tracking-wider text-emerald-400 flex items-center gap-1.5">
                <Languages className="w-4 h-4" /> Bedside Patient-Speak Phrases
              </div>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
                {mod.phrases.map((ph, i) => (
                  <div key={i} className="rounded-xl p-3 bg-[var(--bg-subtle)] border border-[var(--border)] text-xs space-y-1">
                    <div className="font-bold text-[var(--accent)]">{ph.intent}</div>
                    <div>&ldquo;{ph.en}&rdquo;</div>
                    {ph.native && <div className="text-sm font-semibold">{ph.native}</div>}
                    {ph.romanized && <div className="italic text-[var(--text-muted)]">{ph.romanized}</div>}
                    {!ph.native && ph.hi && <div className="italic text-[var(--text-muted)]">{ph.hi}</div>}
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}

      {/* ============= CASES ============= */}
      {tab === 'cases' && (
        <div className="space-y-3">
          {mod.cases.length === 0 ? (
            <div className="card-surface rounded-2xl p-6 text-center text-sm text-[var(--text-muted)]">
              No branching cases in this module yet. Try the Drills or Clearance Test!
            </div>
          ) : (
            <>
              {mod.cases.length > 1 && (
                <div className="flex gap-1.5 flex-wrap">
                  {mod.cases.map((c, i) => (
                    <button
                      key={c.id}
                      type="button"
                      onClick={() => setActiveCaseIdx(i)}
                      className={`px-3 py-1 rounded-full text-xs font-bold border ${
                        activeCaseIdx === i ? 'bg-[var(--accent)] text-white dark:text-slate-950' : 'bg-[var(--bg-subtle)] border-[var(--border)]'
                      }`}
                    >
                      {c.title}
                    </button>
                  ))}
                </div>
              )}
              <CasePlayer caseDef={mod.cases[activeCaseIdx]} />
            </>
          )}
        </div>
      )}

      {/* ============= DRILLS (All True Interactive Formats) ============= */}
      {tab === 'drills' && (
        <div className="space-y-3">
          <div className="flex flex-wrap gap-1.5">
            {drillTypes.map((t) => (
              <button
                key={t}
                type="button"
                onClick={() => {
                  setDrillFilter(t);
                  setDrillIdx(0);
                }}
                className={`px-3 py-1 rounded-full text-xs font-bold border uppercase ${
                  drillFilter === t
                    ? 'bg-[var(--accent)] text-white dark:text-slate-950 border-[var(--accent)]'
                    : 'bg-[var(--bg-elevated)] border-[var(--border)] text-[var(--text-muted)]'
                }`}
              >
                {t}
              </button>
            ))}
          </div>
          {practicePool.length > 0 ? (
            <>
              <div className="text-xs font-mono text-[var(--text-muted)] px-1">
                Drill {(drillIdx % practicePool.length) + 1} / {practicePool.length}
              </div>
              <DrillRenderer
                drill={practicePool[drillIdx % practicePool.length]}
                keyPrefix={`mod-${mod.id}-${drillFilter}-${drillIdx}-`}
                onAnswered={(ok) => recordDrillResult(practicePool[drillIdx % practicePool.length], ok)}
                onNext={() => setDrillIdx((i) => (i + 1) % practicePool.length)}
              />
            </>
          ) : (
            <div className="card-surface rounded-2xl p-6 text-center text-sm text-[var(--text-muted)]">
              No drills of this type in this module.
            </div>
          )}
        </div>
      )}

      {/* ============= CLEARANCE TEST ============= */}
      {tab === 'test' && (
        <div className="space-y-4">
          {!testStarted ? (
            <div className="card-surface rounded-2xl p-5 space-y-4">
              <h2 className="text-lg font-extrabold">Clearance Test — {mod.title}</h2>
              <p className="text-sm text-[var(--text-muted)]">
                Score <strong>≥ 80%</strong> to clear this module and earn <strong>+75 XP</strong>. Missed items go straight into your Red-Tag Boss Queue in their <strong>true interactive format</strong>.
              </p>
              <label className="flex items-center gap-2 text-sm cursor-pointer">
                <input
                  type="checkbox"
                  checked={mixedTest}
                  onChange={(e) => setMixedTest(e.target.checked)}
                  className="accent-[var(--accent)]"
                />
                Include interactive Sequence / Tray Loadout / Spotter / Lab questions (recommended!)
              </label>
              <button
                type="button"
                disabled={testPool.length === 0}
                onClick={() => {
                  setTestStarted(true);
                  setTestIdx(0);
                  setTestCorrect(0);
                  setTestFinished(false);
                }}
                className="w-full py-3 rounded-xl bg-[var(--accent)] text-white dark:text-slate-950 font-black text-sm disabled:opacity-40"
              >
                Start Clearance Test ({testPool.length} Questions) →
              </button>
            </div>
          ) : testFinished ? (
            <div className="card-surface rounded-2xl p-6 text-center space-y-3">
              <Trophy className="w-10 h-10 mx-auto text-amber-400" />
              <div className="text-2xl font-black">
                {testCorrect} / {testPool.length} ({Math.round((testCorrect / testPool.length) * 100)}%)
              </div>
              <div className={`text-sm font-bold ${Math.round((testCorrect / testPool.length) * 100) >= 80 ? 'text-emerald-400' : 'text-rose-400'}`}>
                {Math.round((testCorrect / testPool.length) * 100) >= 80
                  ? 'CLEARED! Module badge updated.'
                  : 'Below 80% — missed questions added to Red-Tag Queue.'}
              </div>
              <button
                type="button"
                onClick={() => setTestStarted(false)}
                className="px-5 py-2.5 rounded-xl bg-[var(--accent)] text-white dark:text-slate-950 font-bold text-sm"
              >
                Done
              </button>
            </div>
          ) : (
            <div className="space-y-2">
              <div className="text-xs font-mono text-[var(--text-muted)] px-1 flex justify-between">
                <span>Test Question {testIdx + 1} / {testPool.length}</span>
                <span>Score: {testCorrect}</span>
              </div>
              <DrillRenderer
                drill={testPool[testIdx]}
                keyPrefix={`test-${mod.id}-${testIdx}-`}
                onAnswered={(ok) => {
                  recordDrillResult(testPool[testIdx], ok, 20);
                  if (ok) setTestCorrect((c) => c + 1);
                }}
                onNext={() => {
                  if (testIdx + 1 >= testPool.length) finishTest(testCorrect);
                  else setTestIdx((i) => i + 1);
                }}
                nextLabel={testIdx + 1 >= testPool.length ? 'Finish & Grade Test →' : 'Next Test Question →'}
              />
            </div>
          )}
        </div>
      )}

      {/* ============= LINKED VIDEOS ============= */}
      {tab === 'videos' && (
        <div className="space-y-3">
          {linkedVideos.map((v) => (
            <div key={v.id} className="card-surface rounded-2xl p-4 flex items-center justify-between gap-3">
              <div>
                <div className="font-bold text-sm">{v.title}</div>
                <div className="text-xs text-[var(--text-muted)]">
                  {v.sourceName} · {v.durationLabel} · {v.storyboard.length} offline steps
                </div>
              </div>
              <button
                type="button"
                onClick={() => openVideoInTheater(v.id)}
                className="px-3 py-2 rounded-xl bg-orange-500 text-slate-950 font-bold text-xs inline-flex items-center gap-1 shrink-0"
              >
                <PlayCircle className="w-4 h-4" /> Watch in Theater
              </button>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
