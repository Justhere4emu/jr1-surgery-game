import { useEffect, useState } from 'react';
import { Activity, Clock, HeartPulse, RotateCcw, Shield, Trophy } from 'lucide-react';
import type { CaseChoice, CaseDef } from '@/types/schema';
import { formatInlineMarkdown } from '@/lib/format';
import { MediaViewer } from './MediaViewer';
import { useGameStore } from '@/store/useGameStore';
import { playSfx } from '@/lib/audio';

interface CasePlayerProps {
  caseDef: CaseDef;
  onComplete?: (stability: number, trust: number, won: boolean) => void;
  onExit?: () => void;
}

export function CasePlayer({ caseDef, onComplete, onExit }: CasePlayerProps) {
  const soundEnabled = useGameStore((s) => s.state.settings.soundEnabled);
  const hapticsEnabled = useGameStore((s) => s.state.settings.hapticsEnabled);
  const recordCaseComplete = useGameStore((s) => s.recordCaseComplete);

  const start = caseDef.nodes[caseDef.startNode];
  const [nodeId, setNodeId] = useState(caseDef.startNode);
  const [stability, setStability] = useState(start?.meters?.stability ?? 70);
  const [trust, setTrust] = useState(start?.meters?.trust ?? 70);
  const [clockMin, setClockMin] = useState(start?.meters?.clockMin ?? 0);
  const [lastFeedback, setLastFeedback] = useState<{ text: string; tone: 'ok' | 'warn' | 'bad' } | null>(null);
  const [history, setHistory] = useState<string[]>([caseDef.startNode]);
  const [logged, setLogged] = useState(false);

  useEffect(() => {
    const s = caseDef.nodes[caseDef.startNode];
    setNodeId(caseDef.startNode);
    setStability(s?.meters?.stability ?? 70);
    setTrust(s?.meters?.trust ?? 70);
    setClockMin(s?.meters?.clockMin ?? 0);
    setLastFeedback(null);
    setHistory([caseDef.startNode]);
    setLogged(false);
  }, [caseDef.id]);

  const node = caseDef.nodes[nodeId];
  const isEnd = Boolean(!node || node.isEnd || node.ending || !node.choices || node.choices.length === 0);
  const isFailEnd =
    node?.outcomeType === 'fail' ||
    /bad|fail|error|disaster/i.test(nodeId) ||
    /error|disaster|avoidable|worsening|fatal/i.test(node?.outcome || '');
  const wonCase = isEnd && !isFailEnd && stability >= 45;

  useEffect(() => {
    if (isEnd && !logged) {
      setLogged(true);
      if (caseDef.moduleId) {
        recordCaseComplete(caseDef.id, caseDef.moduleId, stability, trust);
      }
      onComplete?.(stability, trust, wonCase);
    }
  }, [isEnd, logged]);

  const restart = () => {
    const s = caseDef.nodes[caseDef.startNode];
    setNodeId(caseDef.startNode);
    setStability(s?.meters?.stability ?? 70);
    setTrust(s?.meters?.trust ?? 70);
    setClockMin(s?.meters?.clockMin ?? 0);
    setLastFeedback(null);
    setHistory([caseDef.startNode]);
    setLogged(false);
  };

  const choose = (choice: CaseChoice) => {
    const dStab = choice.delta?.stability ?? 0;
    const dTrust = choice.delta?.trust ?? 0;
    const dClock = choice.delta?.clockMin ?? 5;
    setStability((v) => Math.max(0, Math.min(100, v + dStab)));
    setTrust((v) => Math.max(0, Math.min(100, v + dTrust)));
    setClockMin((v) => v + dClock);

    const tone = dStab < 0 || choice.fatal ? 'bad' : choice.optimal || dStab > 0 || dTrust > 0 ? 'ok' : 'warn';
    const fbText = choice.feedback || choice.hint;
    if (fbText) setLastFeedback({ text: fbText, tone });
    else setLastFeedback(null);

    playSfx(tone === 'bad' ? 'wrong' : 'correct', soundEnabled, hapticsEnabled);
    if (choice.nextNode && caseDef.nodes[choice.nextNode]) {
      setNodeId(choice.nextNode);
      setHistory((h) => [...h, choice.nextNode!]);
    }
  };

  if (!node) return null;

  const ecgColor = stability >= 65 ? '#34d399' : stability >= 35 ? '#fbbf24' : '#f87171';

  return (
    <div className="card-surface rounded-2xl overflow-hidden pop-in">
      {/* Live Bedside Monitor Bar */}
      <div className="bg-[#050a10] text-slate-100 p-3.5 border-b border-white/10 space-y-2.5">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div className="flex items-center gap-2">
            <span className="w-2.5 h-2.5 rounded-full pulse-dot" style={{ backgroundColor: ecgColor }} />
            <span className="text-xs font-bold uppercase tracking-widest text-slate-400">
              Live Case Monitor
            </span>
            <span className="text-sm font-bold text-white">{caseDef.title}</span>
          </div>
          <div className="flex items-center gap-2 text-xs font-mono text-sky-300">
            <Clock className="w-3.5 h-3.5" /> T+{clockMin} min
          </div>
        </div>

        {/* Animated ECG trace */}
        <svg viewBox="0 0 600 44" className="w-full h-9 rounded bg-black/50 border border-white/5">
          <path
            d="M0,26 L45,26 L55,22 L62,26 L75,26 L82,30 L90,6 L98,38 L106,26 L120,26 L132,20 L146,26 L195,26 L205,22 L212,26 L225,26 L232,30 L240,6 L248,38 L256,26 L270,26 L282,20 L296,26 L345,26 L355,22 L362,26 L375,26 L382,30 L390,6 L398,38 L406,26 L420,26 L432,20 L446,26 L495,26 L505,22 L512,26 L525,26 L532,30 L540,6 L548,38 L556,26 L600,26"
            fill="none"
            stroke={ecgColor}
            strokeWidth="2.2"
            className="ecg-line"
          />
        </svg>

        {node.vitals && (
          <div className="font-mono text-xs sm:text-sm font-bold flex items-center gap-2" style={{ color: ecgColor }}>
            <Activity className="w-4 h-4 shrink-0" />
            <span dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(node.vitals) }} />
          </div>
        )}

        <div className="grid grid-cols-2 gap-3 pt-1">
          <div>
            <div className="flex justify-between text-[11px] font-mono mb-1">
              <span className="inline-flex items-center gap-1 text-slate-300"><HeartPulse className="w-3 h-3" /> Stability</span>
              <span style={{ color: ecgColor }}>{stability}%</span>
            </div>
            <div className="h-2 rounded-full bg-white/10 overflow-hidden">
              <div className="h-full transition-all duration-300" style={{ width: `${stability}%`, backgroundColor: ecgColor }} />
            </div>
          </div>
          <div>
            <div className="flex justify-between text-[11px] font-mono mb-1">
              <span className="inline-flex items-center gap-1 text-slate-300"><Shield className="w-3 h-3" /> Trust</span>
              <span className="text-sky-300">{trust}%</span>
            </div>
            <div className="h-2 rounded-full bg-white/10 overflow-hidden">
              <div className="h-full bg-sky-400 transition-all duration-300" style={{ width: `${trust}%` }} />
            </div>
          </div>
        </div>
      </div>

      {/* Case Content */}
      <div className="p-4 sm:p-5 space-y-4">
        {lastFeedback && (
          <div
            className={`p-3 rounded-xl text-sm border ${
              lastFeedback.tone === 'ok'
                ? 'bg-emerald-500/10 border-emerald-500/35 text-emerald-700 dark:text-emerald-200'
                : lastFeedback.tone === 'bad'
                ? 'bg-rose-500/10 border-rose-500/35 text-rose-700 dark:text-rose-200'
                : 'bg-amber-500/10 border-amber-500/35 text-amber-700 dark:text-amber-200'
            }`}
          >
            <span dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(lastFeedback.text) }} />
          </div>
        )}

        <div className="text-[15px] leading-relaxed font-medium" dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(node.prompt || node.outcome || node.summary || '') }} />

        {node.labs && (
          <div className="grid grid-cols-2 sm:grid-cols-3 gap-2">
            {Object.entries(node.labs).map(([k, v]) => (
              <div key={k} className="p-2 rounded-lg bg-[var(--bg-subtle)] border border-[var(--border)] font-mono">
                <div className="text-[10px] text-[var(--text-muted)] uppercase">{k}</div>
                <div className="text-xs font-bold">{v}</div>
              </div>
            ))}
          </div>
        )}

        {node.image && <MediaViewer media={node.image} />}

        {!isEnd ? (
          <div className="space-y-2">
            <div className="text-[11px] font-bold uppercase tracking-wider text-[var(--accent)]">
              Step {history.length} · What is your immediate move?
            </div>
            {(node.choices || []).map((ch, idx) => (
              <button
                key={idx}
                type="button"
                onClick={() => choose(ch)}
                className="w-full text-left p-3.5 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] hover:border-[var(--accent)] hover:bg-[var(--accent-soft)] transition-all text-sm font-medium flex items-start gap-3"
              >
                <span className="w-6 h-6 rounded-lg bg-[var(--accent-soft)] text-[var(--accent)] font-mono text-xs font-extrabold flex items-center justify-center shrink-0">
                  {idx + 1}
                </span>
                <span className="flex-1 leading-snug" dangerouslySetInnerHTML={{ __html: formatInlineMarkdown(ch.label) }} />
              </button>
            ))}
          </div>
        ) : (
          <div
            className={`rounded-2xl p-4 border space-y-3 ${
              wonCase
                ? 'bg-emerald-500/10 border-emerald-500/35'
                : 'bg-rose-500/10 border-rose-500/35'
            }`}
          >
            <div
              className={`flex items-center gap-2 font-extrabold text-base ${
                wonCase ? 'text-emerald-600 dark:text-emerald-300' : 'text-rose-600 dark:text-rose-300'
              }`}
            >
              <Trophy className="w-5 h-5" /> {node.outcome || (wonCase ? 'Case Debrief Complete' : 'Suboptimal Outcome')}
            </div>
            {(node.teachingPoint || node.summary || node.debrief) && (
              <p
                className="text-sm leading-relaxed"
                dangerouslySetInnerHTML={{
                  __html: formatInlineMarkdown(node.teachingPoint || node.summary || node.debrief),
                }}
              />
            )}
            <div className="flex flex-wrap gap-2 text-xs font-mono">
              <span className="px-2.5 py-1 rounded-full bg-black/10 dark:bg-white/10">Final Stability: {stability}%</span>
              <span className="px-2.5 py-1 rounded-full bg-black/10 dark:bg-white/10">Trust: {trust}%</span>
              <span className="px-2.5 py-1 rounded-full bg-black/10 dark:bg-white/10">Elapsed: {clockMin} min</span>
            </div>
            <div className="flex gap-2">
              <button
                type="button"
                onClick={restart}
                className="px-4 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] text-sm font-semibold inline-flex items-center gap-1.5"
              >
                <RotateCcw className="w-4 h-4" /> Replay Case
              </button>
              {onExit && (
                <button
                  type="button"
                  onClick={onExit}
                  className="flex-1 py-2 rounded-xl bg-[var(--accent)] text-white dark:text-slate-950 text-sm font-bold"
                >
                  Continue →
                </button>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
