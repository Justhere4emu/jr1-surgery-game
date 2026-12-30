import { useRef, useState } from 'react';
import {
  Cloud,
  Download,
  HardDriveDownload,
  History,
  KeyRound,
  RefreshCw,
  RotateCcw,
  Upload,
} from 'lucide-react';
import { useGameStore } from '@/store/useGameStore';
import { cacheAllMediaOffline, exportSaveDownload, getApiKey, setApiKey } from '@/lib/storage';
import { createSecretGist, getCloudConfig, setCloudConfig } from '@/lib/cloudSync';

export function SettingsView() {
  const state = useGameStore((s) => s.state);
  const modules = useGameStore((s) => s.modules);
  const videos = useGameStore((s) => s.videos);
  const updateSettings = useGameStore((s) => s.updateSettings);
  const applySaveImport = useGameStore((s) => s.applySaveImport);
  const markExported = useGameStore((s) => s.markExported);
  const resetAllProgress = useGameStore((s) => s.resetAllProgress);
  const pushToast = useGameStore((s) => s.pushToast);
  const pullFromClassicApp = useGameStore((s) => s.pullFromClassicApp);
  const pushToClassicApp = useGameStore((s) => s.pushToClassicApp);
  const syncCloudNow = useGameStore((s) => s.syncCloudNow);
  const cloudStatus = useGameStore((s) => s.cloudStatus);
  const cloudMessage = useGameStore((s) => s.cloudMessage);

  const fileRef = useRef<HTMLInputElement>(null);
  const [importMode, setImportMode] = useState<'merge' | 'replace'>('merge');
  const [apiKeyInput, setApiKeyInput] = useState(() => getApiKey());
  const [caching, setCaching] = useState(false);
  const [cacheStatus, setCacheStatus] = useState<string | null>(null);

  const initCloud = getCloudConfig();
  const [cloudToken, setCloudToken] = useState(initCloud.token);
  const [cloudGistId, setCloudGistId] = useState(initCloud.gistId);
  const [cloudAuto, setCloudAuto] = useState(initCloud.autoSync);
  const [creatingGist, setCreatingGist] = useState(false);

  const handleSaveCloud = () => {
    setCloudConfig({ token: cloudToken, gistId: cloudGistId, autoSync: cloudAuto });
    pushToast('Cloud sync settings saved locally!', 'ok');
    if (cloudToken.trim() && cloudGistId.trim()) void syncCloudNow(false);
  };

  const handleCreateGist = async () => {
    if (!cloudToken.trim()) {
      pushToast('Paste your GitHub token (with Gists read/write) first!', 'warn');
      return;
    }
    setCreatingGist(true);
    try {
      const id = await createSecretGist(state, cloudToken.trim());
      setCloudGistId(id);
      setCloudConfig({ token: cloudToken.trim(), gistId: id, autoSync: true });
      setCloudAuto(true);
      pushToast('Private Cloud Save created! Copy this Gist ID to your phone.', 'ok');
      void syncCloudNow(true);
    } catch (err) {
      pushToast(err instanceof Error ? err.message : 'Failed to create cloud save', 'danger');
    }
    setCreatingGist(false);
  };

  const handleFile = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    try {
      const json = JSON.parse(await file.text());
      applySaveImport(json, importMode);
    } catch {
      pushToast('Invalid JSON save file', 'danger');
    }
    e.target.value = '';
  };

  const handleCacheAll = async () => {
    setCaching(true);
    setCacheStatus('Caching all clinical images & JSON packs...');
    const imgSet = new Set<string>();
    modules.forEach((m) => {
      m.briefing.forEach((b) => b.media?.forEach((md) => imgSet.add(md.src)));
      m.drills.forEach((d) => {
        if ('media' in d && d.media?.src) imgSet.add(d.media.src);
      });
    });
    videos.forEach((v) => v.storyboard.forEach((fr) => { if (fr.image) imgSet.add(fr.image); }));
    const dataUrls = [
      './data/legacy/registry.json',
      './data/new/registry.json',
      './data/new/videos.json',
      './data/new/instruments.json',
      './data/new/day1.json',
      './data/abbreviations.json',
    ];
    try {
      const [leg, nw, inst, d1] = await Promise.all([
        fetch('./data/legacy/registry.json').then((r) => (r.ok ? r.json() : { packs: [] })),
        fetch('./data/new/registry.json').then((r) => (r.ok ? r.json() : { packs: [] })),
        fetch('./data/new/instruments.json').then((r) => (r.ok ? r.json() : { instruments: [] })),
        fetch('./data/new/day1.json').then((r) => (r.ok ? r.json() : { skills: [] })),
      ]);
      [...(leg.packs || []), ...(nw.packs || [])].forEach((p: { path?: string }) => {
        if (p.path) dataUrls.push(p.path);
      });
      (inst.instruments || []).forEach((it: { media?: { src?: string } }) => {
        if (it.media?.src) imgSet.add(it.media.src);
      });
      (d1.skills || []).forEach((sk: { media?: { src?: string }[] }) => {
        sk.media?.forEach((md) => { if (md.src) imgSet.add(md.src); });
      });
    } catch {
      // fallback to base list
    }
    const res = await cacheAllMediaOffline(Array.from(imgSet), Array.from(new Set(dataUrls)));
    setCaching(false);
    setCacheStatus(`Cached ${res.cached} / ${res.total} files locally for instant offline duty access.`);
    pushToast(`Offline cache ready (${res.cached}/${res.total})`, 'ok');
  };

  return (
    <div className="max-w-3xl mx-auto space-y-4 pop-in">
      <div className="card-surface rounded-2xl p-5">
        <h1 className="text-xl font-black">Settings, Backups &amp; Classic Switch</h1>
        <p className="text-xs text-[var(--text-muted)]">All progress &amp; API keys stay strictly on your device.</p>
      </div>

      {/* Classic App 1-Button Switch + 1-Tap Sync */}
      <section className="card-surface rounded-2xl p-4 sm:p-5 border-amber-500/35 space-y-3">
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3">
          <div>
            <h2 className="font-extrabold text-sm flex items-center gap-2">
              <History className="w-4 h-4 text-amber-400" /> Classic JR1 Night Duty App — 1-Tap Sync
            </h2>
            <p className="text-xs text-[var(--text-muted)] mt-0.5">
              Same-browser direct sync with <code>jr1_night_duty_db</code> / <code>jr1_fallback_state</code> — no JSON download needed!
            </p>
          </div>
          <a
            href="./legacy/index.html"
            className="px-4 py-2 rounded-xl bg-amber-400 text-slate-950 font-black text-xs text-center shrink-0 hover:opacity-90"
          >
            Open Classic App →
          </a>
        </div>
        <div className="flex flex-wrap gap-2">
          <button
            type="button"
            onClick={() => void pullFromClassicApp()}
            className="px-3.5 py-2 rounded-xl bg-[var(--accent-soft)] text-[var(--accent)] border border-[var(--accent)]/40 font-bold text-xs inline-flex items-center gap-1.5 hover:opacity-90"
          >
            <Download className="w-3.5 h-3.5" /> 1-Tap Pull from Old App
          </button>
          <button
            type="button"
            onClick={() => void pushToClassicApp()}
            className="px-3.5 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] hover:border-amber-400 font-bold text-xs inline-flex items-center gap-1.5"
          >
            <Upload className="w-3.5 h-3.5" /> Push Progress → Old App
          </button>
        </div>
      </section>

      {/* Auto Cloud Sync on Start (Every Device via Secret GitHub Gist) */}
      <section className="card-surface rounded-2xl p-4 sm:p-5 border-sky-500/35 space-y-3">
        <div className="flex flex-wrap items-center justify-between gap-2">
          <div>
            <h2 className="font-extrabold text-sm flex items-center gap-2">
              <Cloud className="w-4 h-4 text-sky-400" /> Auto Cloud Sync (PC ↔ Phone on Start)
            </h2>
            <p className="text-xs text-[var(--text-muted)] mt-0.5">
              Uses your own <strong>secret GitHub Gist</strong> (free, private, app stays live on Pages). Auto-syncs on app start + 5s after any progress!
            </p>
          </div>
          {cloudStatus !== 'idle' && (
            <span
              className={`px-2.5 py-1 rounded-full text-[10px] font-bold ${
                cloudStatus === 'synced'
                  ? 'bg-emerald-500/15 text-emerald-400'
                  : cloudStatus === 'syncing'
                  ? 'bg-sky-500/15 text-sky-400'
                  : cloudStatus === 'offline'
                  ? 'bg-amber-500/15 text-amber-400'
                  : 'bg-rose-500/15 text-rose-400'
              }`}
            >
              {cloudMessage || cloudStatus}
            </span>
          )}
        </div>

        <ol className="text-[11px] text-[var(--text-muted)] list-decimal pl-4 space-y-0.5">
          <li>Create a GitHub Token (classic or fine-grained) with <strong>Gists (Read &amp; Write)</strong> only.</li>
          <li>Paste it below → tap <strong>Create Private Cloud Save</strong> once (on your main device).</li>
          <li>Paste the same Token + Gist ID once on your phone — every future start auto-syncs!</li>
        </ol>

        <div className="space-y-2">
          <input
            type="password"
            value={cloudToken}
            onChange={(e) => setCloudToken(e.target.value)}
            placeholder="GitHub token (stored only in localStorage, never exported)"
            className="w-full px-3 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] text-xs font-mono"
          />
          <div className="flex flex-col sm:flex-row gap-2">
            <input
              type="text"
              value={cloudGistId}
              onChange={(e) => setCloudGistId(e.target.value)}
              placeholder="Secret Gist ID (auto-filled when created)"
              className="flex-1 px-3 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] text-xs font-mono"
            />
            <label className="inline-flex items-center gap-2 text-xs font-semibold px-3 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] cursor-pointer shrink-0">
              <input
                type="checkbox"
                checked={cloudAuto}
                onChange={(e) => setCloudAuto(e.target.checked)}
                className="accent-sky-400"
              />
              Auto-sync on start
            </label>
          </div>
        </div>

        <div className="flex flex-wrap gap-2">
          <button
            type="button"
            disabled={creatingGist}
            onClick={() => void handleCreateGist()}
            className="px-3.5 py-2 rounded-xl bg-emerald-500 text-slate-950 font-bold text-xs disabled:opacity-50"
          >
            {creatingGist ? 'Creating...' : 'Create Private Cloud Save'}
          </button>
          <button
            type="button"
            onClick={handleSaveCloud}
            className="px-3.5 py-2 rounded-xl bg-sky-500 text-slate-950 font-bold text-xs"
          >
            Save &amp; Connect
          </button>
          <button
            type="button"
            disabled={cloudStatus === 'syncing' || !cloudToken.trim() || !cloudGistId.trim()}
            onClick={() => void syncCloudNow(false)}
            className="px-3.5 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] hover:border-sky-400 font-bold text-xs inline-flex items-center gap-1.5 disabled:opacity-40"
          >
            <RefreshCw className={`w-3.5 h-3.5 ${cloudStatus === 'syncing' ? 'animate-spin' : ''}`} /> Sync Now
          </button>
        </div>
      </section>

      {/* Save Import / Export */}
      <section className="card-surface rounded-2xl p-4 sm:p-5 space-y-3">
        <h2 className="font-extrabold text-sm">Save Backup (<code>jr1_save.json</code> compatible)</h2>
        <div className="text-xs text-[var(--text-muted)]">
          Current: <strong>{Object.keys(state.progress).length}</strong> progress entries ·{' '}
          <strong>{state.xp} XP</strong> · <strong>{state.streak.days}d</strong> streak ·{' '}
          <strong>{state.shiftHistory.length}</strong> shifts logged.
        </div>
        <div className="flex items-center gap-3 text-xs">
          <label className="inline-flex items-center gap-1.5 cursor-pointer">
            <input type="radio" checked={importMode === 'merge'} onChange={() => setImportMode('merge')} />
            Merge with existing
          </label>
          <label className="inline-flex items-center gap-1.5 cursor-pointer">
            <input type="radio" checked={importMode === 'replace'} onChange={() => setImportMode('replace')} />
            Replace all progress
          </label>
        </div>
        <div className="flex flex-wrap gap-2">
          <input ref={fileRef} type="file" accept=".json,application/json" className="hidden" onChange={handleFile} />
          <button
            type="button"
            onClick={() => fileRef.current?.click()}
            className="px-4 py-2 rounded-xl bg-[var(--accent)] text-white dark:text-slate-950 font-bold text-xs inline-flex items-center gap-1.5"
          >
            <Upload className="w-4 h-4" /> Import Save JSON
          </button>
          <button
            type="button"
            onClick={() => {
              exportSaveDownload(state);
              markExported();
              pushToast('Backup JSON downloaded!', 'ok');
            }}
            className="px-4 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] font-bold text-xs inline-flex items-center gap-1.5"
          >
            <Download className="w-4 h-4" /> Export Save JSON
          </button>
        </div>
      </section>

      {/* Offline Media Caching */}
      <section className="card-surface rounded-2xl p-4 sm:p-5 space-y-3">
        <h2 className="font-extrabold text-sm flex items-center gap-2">
          <HardDriveDownload className="w-4 h-4 text-emerald-400" /> Offline Media Cache
        </h2>
        <p className="text-xs text-[var(--text-muted)]">
          Pre-download every clinical image and syllabus JSON pack onto your phone for zero-latency offline duty viewing (great on unlimited 5G!).
        </p>
        <button
          type="button"
          disabled={caching}
          onClick={handleCacheAll}
          className="px-4 py-2 rounded-xl bg-emerald-500 text-slate-950 font-bold text-xs disabled:opacity-50"
        >
          {caching ? 'Caching...' : 'Cache All Images & Packs Offline'}
        </button>
        {cacheStatus && <div className="text-xs font-mono text-emerald-400">{cacheStatus}</div>}
      </section>

      {/* Preferences */}
      <section className="card-surface rounded-2xl p-4 sm:p-5 space-y-3">
        <h2 className="font-extrabold text-sm">Preferences</h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 text-sm">
          <label className="flex items-center justify-between p-3 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] cursor-pointer">
            <span>Monitor Sound Effects</span>
            <input
              type="checkbox"
              checked={state.settings.soundEnabled}
              onChange={(e) => updateSettings({ soundEnabled: e.target.checked })}
              className="accent-[var(--accent)]"
            />
          </label>
          <label className="flex items-center justify-between p-3 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] cursor-pointer">
            <span>Mobile Haptic Feedback</span>
            <input
              type="checkbox"
              checked={state.settings.hapticsEnabled}
              onChange={(e) => updateSettings({ hapticsEnabled: e.target.checked })}
              className="accent-[var(--accent)]"
            />
          </label>
          <label className="flex items-center justify-between p-3 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] cursor-pointer">
            <span>Dark Night-Duty Theme</span>
            <input
              type="checkbox"
              checked={state.settings.theme === 'dark'}
              onChange={(e) => updateSettings({ theme: e.target.checked ? 'dark' : 'light' })}
              className="accent-[var(--accent)]"
            />
          </label>
          <label className="flex items-center justify-between p-3 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] cursor-pointer">
            <span>Default Timer</span>
            <input
              type="checkbox"
              checked={state.settings.timerEnabled}
              onChange={(e) => updateSettings({ timerEnabled: e.target.checked })}
              className="accent-[var(--accent)]"
            />
          </label>
        </div>
      </section>

      {/* Local-Only Gemini API Key */}
      <section className="card-surface rounded-2xl p-4 sm:p-5 space-y-2.5">
        <h2 className="font-extrabold text-sm flex items-center gap-2">
          <KeyRound className="w-4 h-4 text-sky-400" /> Local Gemini API Key (Optional)
        </h2>
        <p className="text-xs text-[var(--text-muted)]">
          Stored strictly in your browser&apos;s <code>localStorage</code> under <code>jr1_local_api_key</code>. Never committed or exported.
        </p>
        <div className="flex gap-2">
          <input
            type="password"
            value={apiKeyInput}
            onChange={(e) => setApiKeyInput(e.target.value)}
            placeholder="AIza..."
            className="flex-1 px-3 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] text-sm font-mono"
          />
          <button
            type="button"
            onClick={() => {
              setApiKey(apiKeyInput);
              pushToast('API key saved locally', 'ok');
            }}
            className="px-4 py-2 rounded-xl bg-[var(--accent)] text-white dark:text-slate-950 font-bold text-xs"
          >
            Save
          </button>
        </div>
      </section>

      {/* Danger Zone */}
      <section className="card-surface rounded-2xl p-4 flex items-center justify-between gap-3 border-rose-500/30">
        <div>
          <div className="font-bold text-sm text-rose-400">Reset Local Progress</div>
          <div className="text-xs text-[var(--text-muted)]">Export a backup first!</div>
        </div>
        <button
          type="button"
          onClick={() => {
            if (confirm('Reset ALL local progress, XP, and shifts?')) resetAllProgress();
          }}
          className="px-3.5 py-2 rounded-xl bg-rose-500/15 hover:bg-rose-500/25 text-rose-400 border border-rose-500/40 text-xs font-bold inline-flex items-center gap-1.5"
        >
          <RotateCcw className="w-3.5 h-3.5" /> Reset
        </button>
      </section>
    </div>
  );
}
