import { useEffect, useState } from 'react';
import { Calculator, X } from 'lucide-react';
import { useGameStore } from '@/store/useGameStore';

type CalcTab = 'burns' | 'abg' | 'fluids' | 'scores';

const TABS: { id: CalcTab; label: string }[] = [
  { id: 'burns', label: 'Burns' },
  { id: 'abg', label: 'ABG / Lytes' },
  { id: 'fluids', label: '4-2-1 Fluids' },
  { id: 'scores', label: 'Scores' },
];

export function CalcDrawer() {
  const open = useGameStore((s) => s.calcOpen);
  const close = useGameStore((s) => s.closeCalc);
  const [tab, setTab] = useState<CalcTab>('burns');

  // Burns state
  const [burnFactor, setBurnFactor] = useState<2 | 3 | 4>(2);
  const [burnWt, setBurnWt] = useState('70');
  const [burnTbsa, setBurnTbsa] = useState('30');
  const [burnHrs, setBurnHrs] = useState('0');

  // ABG / Electrolytes state
  const [na, setNa] = useState('136');
  const [cl, setCl] = useState('110');
  const [hco, setHco] = useState('14');
  const [alb, setAlb] = useState('2.0');
  const [pco, setPco] = useState('40');
  const [glu, setGlu] = useState('100');

  // Pediatric 4-2-1 state
  const [pedWt, setPedWt] = useState('16');

  // Scores state
  const [boeyShock, setBoeyShock] = useState(false);
  const [boeyDelay, setBoeyDelay] = useState(false);
  const [boeyComorbid, setBoeyComorbid] = useState(false);

  const [twSwell, setTwSwell] = useState(false);
  const [twHard, setTwHard] = useState(false);
  const [twCrem, setTwCrem] = useState(false);
  const [twNv, setTwNv] = useState(false);
  const [twHigh, setTwHigh] = useState(false);

  const [airVom, setAirVom] = useState(false);
  const [airRif, setAirRif] = useState(false);
  const [airReb, setAirReb] = useState(0);
  const [airTmp, setAirTmp] = useState(0);
  const [airPmn, setAirPmn] = useState(0);
  const [airWbc, setAirWbc] = useState(0);
  const [airCrp, setAirCrp] = useState(0);

  const [cpBil, setCpBil] = useState(1);
  const [cpAlb, setCpAlb] = useState(1);
  const [cpInr, setCpInr] = useState(1);
  const [cpAsc, setCpAsc] = useState(1);
  const [cpEnc, setCpEnc] = useState(1);

  const [rcriSurg, setRcriSurg] = useState(false);
  const [rcriIhd, setRcriIhd] = useState(false);
  const [rcriChf, setRcriChf] = useState(false);
  const [rcriCvd, setRcriCvd] = useState(false);
  const [rcriDm, setRcriDm] = useState(false);
  const [rcriCr, setRcriCr] = useState(false);

  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') close();
    };
    const onPop = () => {
      useGameStore.setState({ calcOpen: false });
    };
    window.addEventListener('keydown', onKey);
    window.addEventListener('popstate', onPop);
    return () => {
      window.removeEventListener('keydown', onKey);
      window.removeEventListener('popstate', onPop);
    };
  }, [open, close]);

  if (!open) return null;

  // Derived Burns
  const wt = Math.max(0, parseFloat(burnWt) || 0);
  const tbsa = Math.max(0, Math.min(100, parseFloat(burnTbsa) || 0));
  const hrs = Math.max(0, parseFloat(burnHrs) || 0);
  const burnTotal = Math.round(burnFactor * wt * tbsa);
  const burnHalf = Math.round(burnTotal / 2);
  const rem8 = Math.max(0, 8 - hrs);
  const rateNow = rem8 > 0 ? Math.round(burnHalf / rem8) : Math.round(burnHalf / 16);
  const rate16 = Math.round(burnHalf / 16);
  const uopLow = (burnFactor === 4 || wt < 30 ? wt * 1.0 : wt * 0.5).toFixed(1);
  const uopHi = (burnFactor === 4 ? wt * 1.5 : wt < 30 ? wt * 1.1 : wt * 1.0).toFixed(1);

  // Derived ABG / Lytes
  const naV = parseFloat(na) || 0;
  const clV = parseFloat(cl) || 0;
  const hcoV = parseFloat(hco) || 0;
  const albRaw = parseFloat(alb);
  const albV = Number.isFinite(albRaw) ? albRaw : 4.0;
  const pcoV = parseFloat(pco);
  const gluV = parseFloat(glu);
  const ag = naV - (clV + hcoV);
  const cAg = ag + 2.5 * (4.0 - albV);
  const wLow = 1.5 * hcoV + 8 - 2;
  const wHi = 1.5 * hcoV + 8 + 2;
  const gDelta = Number.isFinite(gluV) && gluV > 100 ? (gluV - 100) / 100 : 0;
  const cNa16 = naV + 1.6 * gDelta;
  const cNa24 = naV + 2.4 * gDelta;

  // Derived 4-2-1
  const pWt = Math.max(0, parseFloat(pedWt) || 0);
  const pedHr = pWt <= 10 ? pWt * 4 : pWt <= 20 ? 40 + (pWt - 10) * 2 : 60 + (pWt - 20) * 1;

  // Derived Scores
  const boey = (boeyShock ? 1 : 0) + (boeyDelay ? 1 : 0) + (boeyComorbid ? 1 : 0);
  const twist = (twSwell ? 2 : 0) + (twHard ? 2 : 0) + (twCrem ? 1 : 0) + (twNv ? 1 : 0) + (twHigh ? 1 : 0);
  const air = (airVom ? 1 : 0) + (airRif ? 1 : 0) + airReb + airTmp + airPmn + airWbc + airCrp;
  const cp = cpBil + cpAlb + cpInr + cpAsc + cpEnc;
  const cpClass = cp <= 6 ? 'A' : cp <= 9 ? 'B' : 'C';
  const rcri =
    (rcriSurg ? 1 : 0) +
    (rcriIhd ? 1 : 0) +
    (rcriChf ? 1 : 0) +
    (rcriCvd ? 1 : 0) +
    (rcriDm ? 1 : 0) +
    (rcriCr ? 1 : 0);

  return (
    <div
      className="fixed inset-0 z-[90] flex justify-end bg-black/60 backdrop-blur-xs"
      onClick={close}
    >
      <aside
        className="w-full max-w-md h-full card-surface flex flex-col border-l border-[var(--border)] pop-in"
        onClick={(e) => e.stopPropagation()}
        role="dialog"
        aria-modal="true"
        aria-label="Offline Bedside Calculators"
      >
        <div className="p-4 border-b border-[var(--border)] flex items-center justify-between gap-2">
          <div className="flex items-center gap-2.5 min-w-0">
            <div className="w-9 h-9 rounded-xl bg-amber-500/15 border border-amber-500/35 flex items-center justify-center shrink-0">
              <Calculator className="w-4 h-4 text-amber-500 dark:text-amber-300" />
            </div>
            <div className="min-w-0">
              <h2 className="font-bold text-base leading-tight truncate">Bedside Calculators</h2>
              <p className="text-xs text-[var(--text-muted)]">100% offline · verify against local hospital SOP</p>
            </div>
          </div>
          <button
            type="button"
            onClick={close}
            className="p-2 rounded-lg hover:bg-[var(--bg-subtle)] shrink-0"
            aria-label="Close calculators drawer"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        <div className="p-3 border-b border-[var(--border)] flex flex-wrap gap-1.5">
          {TABS.map((t) => (
            <button
              key={t.id}
              type="button"
              onClick={() => setTab(t.id)}
              className={`px-3 py-1.5 rounded-full text-xs font-bold border transition-all ${
                tab === t.id
                  ? 'bg-amber-400 text-slate-950 border-amber-400'
                  : 'bg-[var(--bg-subtle)] border-[var(--border)] text-[var(--text-muted)] hover:border-amber-400/60'
              }`}
            >
              {t.label}
            </button>
          ))}
        </div>

        <div className="flex-1 overflow-y-auto p-3.5 space-y-3 text-xs">
          {tab === 'burns' && (
            <div className="rounded-2xl p-3.5 bg-[var(--bg-subtle)] border border-[var(--border)] space-y-3">
              <div className="font-extrabold text-sm">ATLS / ABA Burns (2 / 3 / 4 mL/kg/%TBSA)</div>
              <label className="block space-y-1">
                <span className="font-bold text-[var(--text-muted)]">Burn Type</span>
                <select
                  value={burnFactor}
                  onChange={(e) => setBurnFactor(Number(e.target.value) as 2 | 3 | 4)}
                  className="w-full px-3 py-2 rounded-xl bg-[var(--bg-elevated)] border border-[var(--border)] text-xs"
                >
                  <option value={2}>Adult Thermal (≥14 yr) — 2 mL/kg/%TBSA</option>
                  <option value={3}>Pediatric Thermal (&lt;14 yr) — 3 mL/kg/%TBSA</option>
                  <option value={4}>Electrical (all ages) — 4 mL/kg/%TBSA</option>
                </select>
              </label>
              <div className="grid grid-cols-2 gap-2">
                <label className="space-y-1">
                  <span className="font-bold text-[var(--text-muted)]">Weight (kg)</span>
                  <input type="number" min={1} step={0.5} value={burnWt} onChange={(e) => setBurnWt(e.target.value)} className="w-full px-3 py-2 rounded-xl bg-[var(--bg-elevated)] border border-[var(--border)]" />
                </label>
                <label className="space-y-1">
                  <span className="font-bold text-[var(--text-muted)]">%TBSA (2°/3° only)</span>
                  <input type="number" min={1} max={100} step={0.5} value={burnTbsa} onChange={(e) => setBurnTbsa(e.target.value)} className="w-full px-3 py-2 rounded-xl bg-[var(--bg-elevated)] border border-[var(--border)]" />
                </label>
              </div>
              <label className="block space-y-1">
                <span className="font-bold text-[var(--text-muted)]">Hours Since Burn Injury</span>
                <input type="number" min={0} max={24} step={0.5} value={burnHrs} onChange={(e) => setBurnHrs(e.target.value)} className="w-full px-3 py-2 rounded-xl bg-[var(--bg-elevated)] border border-[var(--border)]" />
              </label>
              <div className="rounded-xl p-3 bg-[var(--bg-elevated)] border border-amber-500/40 space-y-1 leading-relaxed">
                <div>24h LR Total: <strong className="text-base font-mono text-amber-500 dark:text-amber-300">{burnTotal.toLocaleString()} mL</strong></div>
                <div>1st 8h Half: <strong>{burnHalf.toLocaleString()} mL</strong> ({rem8 > 0 ? `${rem8.toFixed(1)} hr left → ${rateNow} mL/hr now` : 'past 8 hr from injury — titrate to UOP'})</div>
                <div>Next 16h Half: <strong>{burnHalf.toLocaleString()} mL</strong> → <strong>{rate16} mL/hr</strong></div>
                <div className="text-[11px] text-[var(--text-muted)] pt-1">
                  UOP target: <strong>{uopLow}–{uopHi} mL/hr</strong> · Threshold: ≥20% TBSA (adult) / ≥10–15% (peds).
                  {wt < 30 && <span className="text-amber-500 dark:text-amber-300 font-bold"> Add D5 maintenance fluid (&lt;30 kg)!</span>}
                  {burnFactor === 4 && <span className="text-rose-400 font-bold"> Watch myoglobinuria/dark urine.</span>}
                </div>
              </div>
            </div>
          )}

          {tab === 'abg' && (
            <div className="rounded-2xl p-3.5 bg-[var(--bg-subtle)] border border-[var(--border)] space-y-3">
              <div className="font-extrabold text-sm">AG, Albumin-Corrected AG, Winter&apos;s &amp; Corrected Na⁺</div>
              <div className="grid grid-cols-2 gap-2">
                {([
                  ['Na⁺ (mEq/L)', na, setNa, '0.5'],
                  ['Cl⁻ (mEq/L)', cl, setCl, '0.5'],
                  ['HCO₃⁻ (mEq/L)', hco, setHco, '0.5'],
                  ['Albumin (g/dL)', alb, setAlb, '0.1'],
                  ['PaCO₂ (mmHg)', pco, setPco, '0.5'],
                  ['Glucose (mg/dL)', glu, setGlu, '1'],
                ] as const).map(([label, val, setter, step]) => (
                  <label key={label} className="space-y-1">
                    <span className="font-bold text-[var(--text-muted)]">{label}</span>
                    <input type="number" step={step} value={val} onChange={(e) => setter(e.target.value)} className="w-full px-3 py-2 rounded-xl bg-[var(--bg-elevated)] border border-[var(--border)]" />
                  </label>
                ))}
              </div>
              <div className="rounded-xl p-3 bg-[var(--bg-elevated)] border border-sky-500/40 space-y-1 leading-relaxed">
                <div>AG: <strong>{ag.toFixed(1)}</strong> · Figge Corrected AG: <strong className="text-base font-mono text-sky-400">{cAg.toFixed(1)}</strong></div>
                <div>
                  Winter&apos;s PaCO₂: <strong>{wLow.toFixed(1)}–{wHi.toFixed(1)} mmHg</strong>
                  {Number.isFinite(pcoV) && (
                    <span className="font-bold text-amber-500 dark:text-amber-300">
                      {pcoV > wHi ? ' → Concurrent resp. acidosis' : pcoV < wLow ? ' → Concurrent resp. alkalosis' : ' → Appropriate compensation'}
                    </span>
                  )}
                </div>
                <div>
                  Corrected Na⁺: <strong>{cNa16.toFixed(1)}</strong> <span className="text-[var(--text-muted)]">(Katz 1.6)</span>
                  {gluV > 400 && <> · <strong>{cNa24.toFixed(1)}</strong> <span className="text-[var(--text-muted)]">(Hillier 2.4)</span></>}
                </div>
                <div className="text-[11px] text-[var(--text-muted)] pt-1">Normal AG ≈ 8–12 mEq/L. Albumin correction: +2.5 per 1 g/dL below 4.0.</div>
              </div>
            </div>
          )}

          {tab === 'fluids' && (
            <div className="rounded-2xl p-3.5 bg-[var(--bg-subtle)] border border-[var(--border)] space-y-3">
              <div className="font-extrabold text-sm">Pediatric 4-2-1 Maintenance Fluids (Holliday-Segar)</div>
              <label className="block space-y-1">
                <span className="font-bold text-[var(--text-muted)]">Child Weight (kg)</span>
                <input type="number" min={1} step={0.5} value={pedWt} onChange={(e) => setPedWt(e.target.value)} className="w-full px-3 py-2 rounded-xl bg-[var(--bg-elevated)] border border-[var(--border)]" />
              </label>
              <div className="rounded-xl p-3 bg-[var(--bg-elevated)] border border-emerald-500/40 space-y-1 leading-relaxed">
                <div>Hourly Rate: <strong className="text-base font-mono text-emerald-400">{pedHr.toFixed(1)} mL/hr</strong></div>
                <div>24-Hour Total: <strong>{Math.round(pedHr * 24).toLocaleString()} mL/day</strong></div>
                <div className="text-[11px] text-[var(--text-muted)] pt-1">
                  4 mL/kg (first 10 kg) + 2 mL/kg (next 10 kg) + 1 mL/kg (&gt;20 kg). Restrict in neonates, renal/cardiac failure &amp; SIADH; use isotonic dextrose maintenance per pediatric SOP.
                </div>
              </div>
            </div>
          )}

          {tab === 'scores' && (
            <div className="space-y-3">
              {/* Boey Score */}
              <div className="rounded-2xl p-3 bg-[var(--bg-subtle)] border border-[var(--border)] space-y-2">
                <div className="font-extrabold">Boey Score (PPU, 0–3)</div>
                {([
                  [boeyShock, setBoeyShock, 'Pre-op shock (SBP <90 mmHg)'],
                  [boeyDelay, setBoeyDelay, 'Delay >24 hr since perforation'],
                  [boeyComorbid, setBoeyComorbid, 'Severe medical comorbidity'],
                ] as const).map(([checked, setter, label]) => (
                  <label key={label} className="flex items-center gap-2 cursor-pointer">
                    <input type="checkbox" checked={checked} onChange={(e) => setter(e.target.checked)} className="accent-amber-400" />
                    <span>{label}</span>
                  </label>
                ))}
                <div className="rounded-lg p-2 bg-[var(--bg-elevated)] font-mono">
                  <strong>{boey} / 3</strong> · {boey === 0 ? 'Lowest risk' : boey === 3 ? 'Very high mortality — ICU/senior review' : 'Elevated mortality risk'}
                </div>
              </div>

              {/* TWIST Score */}
              <div className="rounded-2xl p-3 bg-[var(--bg-subtle)] border border-[var(--border)] space-y-2">
                <div className="font-extrabold">TWIST Score (Testicular Torsion, 0–7)</div>
                {([
                  [twSwell, setTwSwell, 'Testicular swelling (+2)'],
                  [twHard, setTwHard, 'Hard testis (+2)'],
                  [twCrem, setTwCrem, 'Absent cremasteric reflex (+1)'],
                  [twNv, setTwNv, 'Nausea / vomiting (+1)'],
                  [twHigh, setTwHigh, 'High-riding testis (+1)'],
                ] as const).map(([checked, setter, label]) => (
                  <label key={label} className="flex items-center gap-2 cursor-pointer">
                    <input type="checkbox" checked={checked} onChange={(e) => setter(e.target.checked)} className="accent-amber-400" />
                    <span>{label}</span>
                  </label>
                ))}
                <div className="rounded-lg p-2 bg-[var(--bg-elevated)] font-mono">
                  <strong>{twist} / 7</strong> · {twist <= 2 ? 'Low risk' : twist <= 4 ? 'Intermediate — urgent Doppler US' : 'HIGH — emergent scrotal exploration!'}
                </div>
              </div>

              {/* AIR Score */}
              <div className="rounded-2xl p-3 bg-[var(--bg-subtle)] border border-[var(--border)] space-y-2">
                <div className="font-extrabold">AIR Score (Appendicitis, 0–12)</div>
                <label className="flex items-center gap-2"><input type="checkbox" checked={airVom} onChange={(e) => setAirVom(e.target.checked)} className="accent-amber-400" /> Vomiting (+1)</label>
                <label className="flex items-center gap-2"><input type="checkbox" checked={airRif} onChange={(e) => setAirRif(e.target.checked)} className="accent-amber-400" /> RIF pain (+1)</label>
                <div className="grid grid-cols-2 gap-2">
                  <label className="space-y-0.5"><span className="text-[var(--text-muted)] font-bold">Rebound / Guarding</span>
                    <select value={airReb} onChange={(e) => setAirReb(Number(e.target.value))} className="w-full p-1.5 rounded-lg bg-[var(--bg-elevated)] border border-[var(--border)]">
                      <option value={0}>None (0)</option><option value={1}>Light (+1)</option><option value={2}>Medium (+2)</option><option value={3}>Strong (+3)</option>
                    </select>
                  </label>
                  <label className="space-y-0.5"><span className="text-[var(--text-muted)] font-bold">Temp ≥38.5°C</span>
                    <select value={airTmp} onChange={(e) => setAirTmp(Number(e.target.value))} className="w-full p-1.5 rounded-lg bg-[var(--bg-elevated)] border border-[var(--border)]">
                      <option value={0}>No (0)</option><option value={1}>Yes (+1)</option>
                    </select>
                  </label>
                  <label className="space-y-0.5"><span className="text-[var(--text-muted)] font-bold">PMN %</span>
                    <select value={airPmn} onChange={(e) => setAirPmn(Number(e.target.value))} className="w-full p-1.5 rounded-lg bg-[var(--bg-elevated)] border border-[var(--border)]">
                      <option value={0}>&lt;70% (0)</option><option value={1}>70–84% (+1)</option><option value={2}>≥85% (+2)</option>
                    </select>
                  </label>
                  <label className="space-y-0.5"><span className="text-[var(--text-muted)] font-bold">WBC (×10³/µL)</span>
                    <select value={airWbc} onChange={(e) => setAirWbc(Number(e.target.value))} className="w-full p-1.5 rounded-lg bg-[var(--bg-elevated)] border border-[var(--border)]">
                      <option value={0}>&lt;10 (0)</option><option value={1}>10–14.9 (+1)</option><option value={2}>≥15 (+2)</option>
                    </select>
                  </label>
                </div>
                <label className="block space-y-0.5"><span className="text-[var(--text-muted)] font-bold">CRP (mg/L)</span>
                  <select value={airCrp} onChange={(e) => setAirCrp(Number(e.target.value))} className="w-full p-1.5 rounded-lg bg-[var(--bg-elevated)] border border-[var(--border)]">
                    <option value={0}>&lt;10 (0)</option><option value={1}>10–49 (+1)</option><option value={2}>≥50 (+2)</option>
                  </select>
                </label>
                <div className="rounded-lg p-2 bg-[var(--bg-elevated)] font-mono">
                  <strong>{air} / 12</strong> · {air <= 4 ? 'Low probability' : air <= 8 ? 'Indeterminate — imaging / active obs' : 'High probability — surgical review'}
                </div>
              </div>

              {/* Child-Pugh */}
              <div className="rounded-2xl p-3 bg-[var(--bg-subtle)] border border-[var(--border)] space-y-2">
                <div className="font-extrabold">Child-Pugh Score (5–15)</div>
                <div className="grid grid-cols-2 gap-2">
                  <label className="space-y-0.5"><span className="text-[var(--text-muted)] font-bold">Bilirubin (mg/dL)</span>
                    <select value={cpBil} onChange={(e) => setCpBil(Number(e.target.value))} className="w-full p-1.5 rounded-lg bg-[var(--bg-elevated)] border border-[var(--border)]">
                      <option value={1}>&lt;2 (1)</option><option value={2}>2–3 (2)</option><option value={3}>&gt;3 (3)</option>
                    </select>
                  </label>
                  <label className="space-y-0.5"><span className="text-[var(--text-muted)] font-bold">Albumin (g/dL)</span>
                    <select value={cpAlb} onChange={(e) => setCpAlb(Number(e.target.value))} className="w-full p-1.5 rounded-lg bg-[var(--bg-elevated)] border border-[var(--border)]">
                      <option value={1}>&gt;3.5 (1)</option><option value={2}>2.8–3.5 (2)</option><option value={3}>&lt;2.8 (3)</option>
                    </select>
                  </label>
                  <label className="space-y-0.5"><span className="text-[var(--text-muted)] font-bold">INR</span>
                    <select value={cpInr} onChange={(e) => setCpInr(Number(e.target.value))} className="w-full p-1.5 rounded-lg bg-[var(--bg-elevated)] border border-[var(--border)]">
                      <option value={1}>&lt;1.7 (1)</option><option value={2}>1.7–2.3 (2)</option><option value={3}>&gt;2.3 (3)</option>
                    </select>
                  </label>
                  <label className="space-y-0.5"><span className="text-[var(--text-muted)] font-bold">Ascites</span>
                    <select value={cpAsc} onChange={(e) => setCpAsc(Number(e.target.value))} className="w-full p-1.5 rounded-lg bg-[var(--bg-elevated)] border border-[var(--border)]">
                      <option value={1}>None (1)</option><option value={2}>Mild / Mod (2)</option><option value={3}>Severe / Refrac (3)</option>
                    </select>
                  </label>
                </div>
                <label className="block space-y-0.5"><span className="text-[var(--text-muted)] font-bold">Encephalopathy</span>
                  <select value={cpEnc} onChange={(e) => setCpEnc(Number(e.target.value))} className="w-full p-1.5 rounded-lg bg-[var(--bg-elevated)] border border-[var(--border)]">
                    <option value={1}>None (1)</option><option value={2}>Grade 1–2 (2)</option><option value={3}>Grade 3–4 (3)</option>
                  </select>
                </label>
                <div className="rounded-lg p-2 bg-[var(--bg-elevated)] font-mono">
                  <strong>{cp} (Class {cpClass})</strong> · {cpClass === 'A' ? '5–6 well-compensated' : cpClass === 'B' ? '7–9 moderate dysfunction' : '10–15 severe / decompensated'}
                </div>
              </div>

              {/* Lee's RCRI */}
              <div className="rounded-2xl p-3 bg-[var(--bg-subtle)] border border-[var(--border)] space-y-2">
                <div className="font-extrabold">Lee&apos;s RCRI (Peri-Op Cardiac Risk, 0–6)</div>
                {([
                  [rcriSurg, setRcriSurg, 'High-risk surgery (intraperitoneal / intrathoracic / vascular)'],
                  [rcriIhd, setRcriIhd, 'Ischemic heart disease'],
                  [rcriChf, setRcriChf, 'Congestive heart failure'],
                  [rcriCvd, setRcriCvd, 'Cerebrovascular disease'],
                  [rcriDm, setRcriDm, 'Insulin-dependent diabetes'],
                  [rcriCr, setRcriCr, 'Pre-op Serum Cr >2.0 mg/dL'],
                ] as const).map(([checked, setter, label]) => (
                  <label key={label} className="flex items-center gap-2 cursor-pointer">
                    <input type="checkbox" checked={checked} onChange={(e) => setter(e.target.checked)} className="accent-amber-400" />
                    <span>{label}</span>
                  </label>
                ))}
                <div className="rounded-lg p-2 bg-[var(--bg-elevated)] font-mono">
                  <strong>{rcri} / 6</strong> · {rcri === 0 ? 'Low (~3.9% MACE)' : rcri === 1 ? 'Intermediate (~6.0%)' : rcri === 2 ? 'Elevated (~10.1%)' : 'High (~15%+) — cardiology / peri-op review'}
                </div>
              </div>
            </div>
          )}
        </div>
      </aside>
    </div>
  );
}
