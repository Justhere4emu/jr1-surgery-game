import { create } from 'zustand';
import type {
  AbbreviationEntry,
  ContentPack,
  Day1AdvancedLink,
  Day1Skill,
  DrillItem,
  GameState,
  ModuleDef,
  NavTab,
  RegistryEntry,
  ShiftRecord,
  UserSettings,
  VideoEntry,
} from '@/types/schema';
import {
  STATE_KEY,
  importSavePayload,
  loadGameState,
  saveGameState,
} from '@/lib/storage';
import {
  getCloudConfig,
  pullFromGist,
  pushToGist,
  readClassicAppState,
  writeClassicAppState,
} from '@/lib/cloudSync';
import { getRankInfo, todayIsoDate } from '@/lib/format';
import { isNavSnapshot, makeNavSnapshot, snapshotsEqual, type NavSnapshot } from '@/lib/history';
import { playSfx } from '@/lib/audio';

export type CloudStatus = 'idle' | 'syncing' | 'synced' | 'offline' | 'error';

export interface ToastItem {
  id: number;
  message: string;
  tone: 'info' | 'ok' | 'warn' | 'danger';
}

interface GameStore {
  ready: boolean;
  loading: boolean;
  error: string | null;

  state: GameState;
  packs: ContentPack[];
  modules: ModuleDef[];
  allDrills: DrillItem[];
  videos: VideoEntry[];
  abbreviations: AbbreviationEntry[];
  day1Skills: Day1Skill[];
  day1AdvancedLinks: Day1AdvancedLink[];

  activeTab: NavTab;
  activeModuleId: string | null;
  selectedVideoId: string | null;
  legendOpen: boolean;
  legendQuery: string;
  calcOpen: boolean;
  rankModalOpen: boolean;
  day1SkillId: string | null;
  sessionCombo: number;
  maxCombo: number;
  toasts: ToastItem[];
  cloudStatus: CloudStatus;
  cloudLastSyncedAt: string | null;
  cloudMessage: string | null;

  boot: () => Promise<void>;
  setTab: (tab: NavTab) => void;
  openModule: (id: string | null) => void;
  openVideoInTheater: (videoId: string) => void;
  clearSelectedVideo: () => void;
  markExported: () => void;
  syncCloudNow: (silent?: boolean) => Promise<void>;
  pullFromClassicApp: () => Promise<void>;
  pushToClassicApp: () => Promise<void>;
  openLegend: (initialQuery?: string) => void;
  closeLegend: () => void;
  setLegendQuery: (q: string) => void;
  openCalc: () => void;
  closeCalc: () => void;
  openRankModal: () => void;
  closeRankModal: () => void;
  openDay1Skill: (skillId: string) => void;
  closeDay1Skill: () => void;
  syncFromHistory: (rawState: unknown) => void;
  pushToast: (message: string, tone?: ToastItem['tone']) => void;
  dismissToast: (id: number) => void;

  updateSettings: (patch: Partial<UserSettings>) => void;
  markBriefingRead: (briefingId: string, moduleId: string) => void;
  recordCaseComplete: (caseId: string, moduleId: string, stability: number, trust: number) => void;
  recordModuleCleared: (moduleId: string, pct: number) => void;
  recordDrillResult: (drill: DrillItem, ok: boolean, xpBase?: number) => void;
  addShiftRecord: (record: Omit<ShiftRecord, 'id' | 'date'>) => void;
  addCustomVideo: (video: VideoEntry) => void;
  removeCustomVideo: (id: string) => void;
  addParkingNote: (text: string, moduleId?: string) => void;
  removeParkingNote: (id: string) => void;
  applySaveImport: (payload: Record<string, unknown>, mode: 'merge' | 'replace') => void;
  bumpDay1Log: (skillId: string, field: 'observed' | 'supervised' | 'independent', delta: 1 | -1) => void;
  toggleDay1TrayItem: (skillId: string, item: string) => void;
  resetDay1Tray: (skillId: string) => void;
  resetCombo: () => void;
  resetAllProgress: () => void;
}

let toastSeq = 1;
let autoPushTimer: ReturnType<typeof setTimeout> | null = null;
let syncInFlight = false;
let syncQueued = false;

function currentSnapshotFromStore(s: {
  activeTab: NavTab;
  activeModuleId: string | null;
  legendOpen: boolean;
  calcOpen: boolean;
  rankModalOpen: boolean;
  day1SkillId: string | null;
}): NavSnapshot {
  return makeNavSnapshot({
    tab: s.activeTab,
    moduleId: s.activeModuleId,
    legendOpen: s.legendOpen,
    calcOpen: s.calcOpen,
    rankModalOpen: s.rankModalOpen,
    day1SkillId: s.day1SkillId,
  });
}

function pushNavHistory(next: NavSnapshot) {
  if (typeof window === 'undefined') return;
  const cur = window.history.state;
  if (isNavSnapshot(cur) && snapshotsEqual(cur, next)) return;
  try {
    window.history.pushState(next, '');
  } catch {
    // ignore history errors
  }
}

function replaceNavHistory(next: NavSnapshot) {
  if (typeof window === 'undefined') return;
  try {
    window.history.replaceState(next, '');
  } catch {
    // ignore history errors
  }
}

function scheduleCloudPush(syncFn: (silent?: boolean) => Promise<void>) {
  const cfg = getCloudConfig();
  if (!cfg.token || !cfg.gistId || !cfg.autoSync) return;
  if (autoPushTimer) clearTimeout(autoPushTimer);
  autoPushTimer = setTimeout(() => {
    void syncFn(true);
  }, 5000);
}

function evaluateNewBadges(state: GameState, modules: ModuleDef[], maxCombo: number): string[] {
  const earned = new Set(state.badges);
  const masteredCount = Object.values(state.progress).filter((p) => p?.mastered).length;
  const clearedIds = new Set<string>();
  Object.values(state.dailyLog).forEach((d) => (d.modulesCleared || []).forEach((m) => clearedIds.add(m)));
  Object.entries(state.progress).forEach(([k, v]) => {
    if (v?.cleared) clearedIds.add(k);
  });

  if (state.shiftHistory.length >= 1) earned.add('first_blood');
  const p1a = [
    'skill-piv-abg',
    'skill-ryles-foley',
    'skill-icd-insertion',
    'skill-id-debride',
    'skill-suturing-knots',
    'skill-instruments-sutures',
  ];
  if (p1a.every((id) => clearedIds.has(id))) earned.add('skills_lab');
  if (clearedIds.has('gs-trauma-xabcde') && clearedIds.has('gs-shock-resus')) earned.add('trauma_bay');
  if (masteredCount >= 25) earned.add('master_25');
  if (masteredCount >= 100) earned.add('master_100');
  if (state.streak.days >= 3) earned.add('streak_3');
  if (state.streak.days >= 7) earned.add('streak_7');
  if (maxCombo >= 5) earned.add('combo_5');

  const spotterIds = new Set(
    modules.flatMap((m) => (m.drills || []).filter((d) => d.type === 'spotter').map((d) => d.id))
  );
  const spotterMastered = Object.entries(state.progress).filter(
    ([id, p]) => p?.mastered && spotterIds.has(id)
  ).length;
  if (spotterMastered >= 10) earned.add('spotter_ace');

  const newMods = new Set(modules.filter((m) => m.origin === 'new').map((m) => m.id));
  const touchedNew = Object.values(state.dailyLog).some((d) =>
    (d.modulesTouched || []).some((m) => newMods.has(m))
  );
  if (touchedNew) earned.add('new_explorer');

  const anyRedTagged = Object.values(state.progress).some((p) => p?.redTagged);
  if (!anyRedTagged && masteredCount >= 10) earned.add('zero_redtag');

  return Array.from(earned);
}

function touchDailyAndStreak(state: GameState, moduleId?: string, clearedId?: string, xpGain = 0): GameState {
  const nowIso = new Date().toISOString();
  const today = todayIsoDate();
  const prevLog = state.dailyLog[today] || { actions: 0, modulesTouched: [], modulesCleared: [], xpEarned: 0 };
  const touched = new Set(prevLog.modulesTouched);
  if (moduleId) touched.add(moduleId);
  const cleared = new Set(prevLog.modulesCleared);
  if (clearedId) cleared.add(clearedId);

  let streakDays = state.streak.days || 0;
  const lastDate = state.streak.lastActiveDate;
  if (lastDate !== today) {
    if (lastDate) {
      const diffMs = new Date(today).getTime() - new Date(lastDate).getTime();
      const diffDays = Math.round(diffMs / 86400000);
      streakDays = diffDays === 1 ? streakDays + 1 : 1;
    } else {
      streakDays = 1;
    }
  }

  return {
    ...state,
    firstActivityAt: state.firstActivityAt || nowIso,
    lastActivityAt: nowIso,
    xp: (state.xp || 0) + xpGain,
    streak: { days: streakDays, lastActiveDate: today },
    dailyLog: {
      ...state.dailyLog,
      [today]: {
        actions: prevLog.actions + 1,
        modulesTouched: Array.from(touched),
        modulesCleared: Array.from(cleared),
        xpEarned: (prevLog.xpEarned || 0) + xpGain,
      },
    },
  };
}

function applyThemeClass(theme: 'dark' | 'light') {
  if (typeof document === 'undefined') return;
  document.documentElement.classList.toggle('dark', theme === 'dark');
  const meta = document.querySelector('meta[name="theme-color"]');
  if (meta) meta.setAttribute('content', theme === 'dark' ? '#0c1520' : '#ffffff');
}

async function fetchJsonSafe<T>(url: string): Promise<T | null> {
  try {
    const res = await fetch(url);
    if (!res.ok) return null;
    return (await res.json()) as T;
  } catch {
    return null;
  }
}

export const useGameStore = create<GameStore>((set, get) => ({
  ready: false,
  loading: true,
  error: null,

  state: loadGameState(),
  packs: [],
  modules: [],
  allDrills: [],
  videos: [],
  abbreviations: [],
  day1Skills: [],
  day1AdvancedLinks: [],

  activeTab: 'dashboard',
  activeModuleId: null,
  selectedVideoId: null,
  legendOpen: false,
  legendQuery: '',
  calcOpen: false,
  rankModalOpen: false,
  day1SkillId: null,
  sessionCombo: 0,
  maxCombo: 0,
  toasts: [],
  cloudStatus: 'idle',
  cloudLastSyncedAt: null,
  cloudMessage: null,

  boot: async () => {
    const state = loadGameState();
    applyThemeClass(state.settings.theme);

    if (typeof navigator !== 'undefined' && navigator.storage?.persist) {
      navigator.storage.persist().catch(() => {});
    }

    try {
      const [legacyReg, newReg, videosData, abbrData, day1Data] = await Promise.all([
        fetchJsonSafe<{ packs: RegistryEntry[] }>('./data/legacy/registry.json'),
        fetchJsonSafe<{ packs: RegistryEntry[] }>('./data/new/registry.json'),
        fetchJsonSafe<{ videos: VideoEntry[] }>('./data/new/videos.json'),
        fetchJsonSafe<([string, string, string, string] | AbbreviationEntry)[] | { entries: AbbreviationEntry[] }>('./data/abbreviations.json'),
        fetchJsonSafe<{ skills: Day1Skill[]; advancedLinks: Day1AdvancedLink[] }>('./data/new/day1.json'),
      ]);

      const rawAbbrs = Array.isArray(abbrData) ? abbrData : abbrData?.entries || [];
      const normalizedAbbrs: AbbreviationEntry[] = rawAbbrs
        .map((row) =>
          Array.isArray(row)
            ? {
                term: String(row[0] ?? ''),
                full: String(row[1] ?? ''),
                category: String(row[2] ?? 'Clinical'),
                note: row[3] ? String(row[3]) : undefined,
              }
            : row
        )
        .filter((e) => Boolean(e.term && e.full))
        .sort((a, b) => a.term.localeCompare(b.term));

      const regEntries = [...(legacyReg?.packs || []), ...(newReg?.packs || [])];
      const loadedPacks = (
        await Promise.all(regEntries.map((entry) => fetchJsonSafe<ContentPack>(entry.path)))
      ).filter((p): p is ContentPack => Boolean(p));

      const modules: ModuleDef[] = [];
      const allDrills: DrillItem[] = [];

      for (const pack of loadedPacks) {
        for (const mod of pack.modules || []) {
          const origin = mod.origin || pack.origin || 'legacy';
          const rawCheat = mod.cheatCard as unknown;
          const normalizedCheat = Array.isArray(rawCheat)
            ? rawCheat
            : rawCheat && typeof rawCheat === 'object' && Array.isArray((rawCheat as { quickRefs?: unknown }).quickRefs)
            ? (rawCheat as { quickRefs: string[] }).quickRefs
            : [];
          const enrichedMod: ModuleDef = {
            ...mod,
            origin,
            cheatCard: normalizedCheat,
            packId: pack.packId,
            packTitle: pack.title,
            svgLibrary: pack.svgLibrary || {},
            cases: (mod.cases || []).map((c) => ({ ...c, moduleId: mod.id, origin })),
            drills: (mod.drills || []).map((d) => ({ ...d, moduleId: mod.id, origin })),
          };
          modules.push(enrichedMod);
          for (const d of enrichedMod.drills) {
            if (!d.deprecated) allDrills.push(d);
          }
        }
      }

      set({
        ready: true,
        loading: false,
        state,
        packs: loadedPacks,
        modules,
        allDrills,
        videos: videosData?.videos || [],
        abbreviations: normalizedAbbrs,
        day1Skills: day1Data?.skills || [],
        day1AdvancedLinks: day1Data?.advancedLinks || [],
      });

      // Seed base history entry so Android/browser Back always steps back 1 view instead of exiting app
      if (typeof window !== 'undefined' && !isNavSnapshot(window.history.state)) {
        replaceNavHistory(currentSnapshotFromStore(get()));
      }

      // Auto-sync on start across every device when Secret Gist is configured
      const cloud = getCloudConfig();
      if (cloud.token && cloud.gistId && cloud.autoSync) {
        void get().syncCloudNow(true);
      }
    } catch (err) {
      set({
        ready: true,
        loading: false,
        error: err instanceof Error ? err.message : 'Failed to load content packs',
      });
    }
  },

  setTab: (tab) => {
    playSfx('tap', get().state.settings.soundEnabled, false);
    const cur = get();
    const nextModuleId = tab === 'syllabus' ? (cur.activeTab === 'syllabus' ? null : cur.activeModuleId) : null;
    const nextState = {
      activeTab: tab,
      activeModuleId: nextModuleId,
      legendOpen: false,
      calcOpen: false,
      rankModalOpen: false,
      day1SkillId: null,
    };
    const nextSnap = currentSnapshotFromStore(nextState);
    if (!snapshotsEqual(currentSnapshotFromStore(cur), nextSnap)) {
      pushNavHistory(nextSnap);
    }
    set(nextState);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  },

  openModule: (id) => {
    playSfx('tap', get().state.settings.soundEnabled, false);
    const cur = get();
    const nextState = {
      activeTab: 'syllabus' as NavTab,
      activeModuleId: id,
      legendOpen: false,
      calcOpen: false,
      rankModalOpen: false,
      day1SkillId: null,
    };
    const nextSnap = currentSnapshotFromStore(nextState);
    if (!snapshotsEqual(currentSnapshotFromStore(cur), nextSnap)) {
      pushNavHistory(nextSnap);
    }
    set(nextState);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  },

  openVideoInTheater: (videoId) => {
    playSfx('tap', get().state.settings.soundEnabled, false);
    const cur = get();
    const nextState = {
      activeTab: 'videos' as NavTab,
      activeModuleId: null,
      selectedVideoId: videoId,
      legendOpen: false,
      calcOpen: false,
      rankModalOpen: false,
      day1SkillId: null,
    };
    const nextSnap = currentSnapshotFromStore(nextState);
    if (!snapshotsEqual(currentSnapshotFromStore(cur), nextSnap)) {
      pushNavHistory(nextSnap);
    }
    set(nextState);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  },

  clearSelectedVideo: () => set({ selectedVideoId: null }),

  markExported: () => {
    const next = { ...get().state, lastBackupAt: new Date().toISOString() };
    saveGameState(next);
    set({ state: next });
  },

  syncCloudNow: async (silent = false) => {
    const cfg = getCloudConfig();
    if (!cfg.token || !cfg.gistId) {
      set({ cloudStatus: 'idle', cloudMessage: 'Not configured' });
      return;
    }
    if (typeof navigator !== 'undefined' && !navigator.onLine) {
      set({ cloudStatus: 'offline', cloudMessage: 'Offline — will sync when online' });
      return;
    }
    if (syncInFlight) {
      syncQueued = true;
      return;
    }
    syncInFlight = true;
    set({ cloudStatus: 'syncing', cloudMessage: 'Syncing with private cloud...' });
    try {
      const remote = await pullFromGist(cfg.token, cfg.gistId);
      const merged = remote ? importSavePayload(get().state, remote, 'merge') : get().state;
      merged.badges = evaluateNewBadges(merged, get().modules, get().maxCombo);
      applyThemeClass(merged.settings.theme);
      saveGameState(merged);
      set({ state: merged });

      await pushToGist(merged, cfg.token, cfg.gistId);
      const nowIso = new Date().toISOString();
      set({
        cloudStatus: 'synced',
        cloudLastSyncedAt: nowIso,
        cloudMessage: `Synced ${new Date(nowIso).toLocaleTimeString()}`,
      });
      if (!silent) {
        get().pushToast('Cloud sync complete! (Merged & pushed)', 'ok');
      }
    } catch (err) {
      const msg = err instanceof Error ? err.message : 'Cloud sync error';
      set({ cloudStatus: 'error', cloudMessage: msg });
      if (!silent) get().pushToast(msg, 'danger');
    } finally {
      syncInFlight = false;
      if (syncQueued) {
        syncQueued = false;
        void get().syncCloudNow(true);
      }
    }
  },

  pullFromClassicApp: async () => {
    const legacy = await readClassicAppState();
    if (!legacy) {
      get().pushToast('No Classic JR1 progress found in this browser yet.', 'warn');
      return;
    }
    const count = legacy.progress && typeof legacy.progress === 'object' ? Object.keys(legacy.progress as object).length : 0;
    if (count === 0) {
      get().pushToast('Classic JR1 storage is empty on this browser.', 'warn');
      return;
    }
    get().applySaveImport(legacy, 'merge');
    scheduleCloudPush(get().syncCloudNow);
  },

  pushToClassicApp: async () => {
    const existing = await readClassicAppState();
    const mergedForClassic = existing ? importSavePayload(get().state, existing, 'merge') : get().state;
    const ok = await writeClassicAppState(mergedForClassic);
    if (ok) {
      if (existing) {
        saveGameState(mergedForClassic);
        set({ state: mergedForClassic });
      }
      get().pushToast('Merged & synced progress → Classic JR1 App!', 'ok');
    } else {
      get().pushToast('Could not write to Classic App storage.', 'danger');
    }
  },

  openLegend: (initialQuery = '') => {
    const cur = get();
    const nextSnap = currentSnapshotFromStore({ ...cur, legendOpen: true });
    if (!cur.legendOpen) {
      pushNavHistory(nextSnap);
    }
    set({ legendOpen: true, legendQuery: initialQuery });
  },

  closeLegend: () => {
    const cur = get();
    if (!cur.legendOpen) return;
    if (typeof window !== 'undefined' && isNavSnapshot(window.history.state) && window.history.state.legendOpen) {
      try {
        window.history.back();
        return;
      } catch {
        // fallback below
      }
    }
    set({ legendOpen: false });
  },

  setLegendQuery: (q) => set({ legendQuery: q }),

  openCalc: () => {
    const cur = get();
    const nextSnap = currentSnapshotFromStore({ ...cur, calcOpen: true });
    if (!cur.calcOpen) {
      pushNavHistory(nextSnap);
    }
    set({ calcOpen: true });
  },

  closeCalc: () => {
    const cur = get();
    if (!cur.calcOpen) return;
    if (typeof window !== 'undefined' && isNavSnapshot(window.history.state) && window.history.state.calcOpen) {
      try {
        window.history.back();
        return;
      } catch {
        // fallback below
      }
    }
    set({ calcOpen: false });
  },

  openRankModal: () => {
    const cur = get();
    const nextSnap = currentSnapshotFromStore({ ...cur, rankModalOpen: true });
    if (!cur.rankModalOpen) {
      pushNavHistory(nextSnap);
    }
    set({ rankModalOpen: true });
  },

  closeRankModal: () => {
    const cur = get();
    if (!cur.rankModalOpen) return;
    if (typeof window !== 'undefined' && isNavSnapshot(window.history.state) && window.history.state.rankModalOpen) {
      try {
        window.history.back();
        return;
      } catch {
        // fallback below
      }
    }
    set({ rankModalOpen: false });
  },

  openDay1Skill: (skillId) => {
    const cur = get();
    const nextSnap = currentSnapshotFromStore({ ...cur, day1SkillId: skillId });
    if (cur.day1SkillId !== skillId) {
      pushNavHistory(nextSnap);
    }
    set({ day1SkillId: skillId });
  },

  closeDay1Skill: () => {
    const cur = get();
    if (!cur.day1SkillId) return;
    if (typeof window !== 'undefined' && isNavSnapshot(window.history.state) && window.history.state.day1SkillId) {
      try {
        window.history.back();
        return;
      } catch {
        // fallback below
      }
    }
    set({ day1SkillId: null });
  },

  syncFromHistory: (rawState) => {
    if (isNavSnapshot(rawState)) {
      set({
        activeTab: rawState.tab,
        activeModuleId: rawState.moduleId,
        legendOpen: rawState.legendOpen,
        calcOpen: rawState.calcOpen,
        rankModalOpen: rawState.rankModalOpen,
        day1SkillId: rawState.day1SkillId,
      });
      return;
    }
    // Fallback if browser pops to a pre-app/empty entry inside the SPA
    set({
      activeTab: 'dashboard',
      activeModuleId: null,
      legendOpen: false,
      calcOpen: false,
      rankModalOpen: false,
      day1SkillId: null,
    });
  },

  pushToast: (message, tone = 'info') => {
    const id = toastSeq++;
    set((s) => ({ toasts: [...s.toasts, { id, message, tone }].slice(-3) }));
    setTimeout(() => {
      set((s) => ({ toasts: s.toasts.filter((t) => t.id !== id) }));
    }, 3400);
  },

  dismissToast: (id) => set((s) => ({ toasts: s.toasts.filter((t) => t.id !== id) })),

  updateSettings: (patch) => {
    const nextSettings = { ...get().state.settings, ...patch };
    if (patch.theme) applyThemeClass(patch.theme);
    const nextState = { ...get().state, settings: nextSettings };
    saveGameState(nextState);
    set({ state: nextState });
  },

  markBriefingRead: (briefingId, moduleId) => {
    const cur = get().state;
    if (cur.progress[briefingId]?.read) return;
    let next = touchDailyAndStreak(cur, moduleId, undefined, 15);
    next = {
      ...next,
      progress: {
        ...next.progress,
        [briefingId]: {
          ...next.progress[briefingId],
          read: true,
          readAt: new Date().toISOString(),
        },
      },
    };
    saveGameState(next);
    set({ state: next });
    get().pushToast('+15 XP · Briefing logged', 'ok');
    scheduleCloudPush(get().syncCloudNow);
  },

  recordCaseComplete: (caseId, moduleId, stability, trust) => {
    const cur = get().state;
    const prev = cur.progress[caseId] || {};
    const xpGain = stability >= 60 ? 50 : 25;
    let next = touchDailyAndStreak(cur, moduleId, undefined, xpGain);
    next = {
      ...next,
      progress: {
        ...next.progress,
        [caseId]: {
          ...prev,
          completed: true,
          attempts: (prev.attempts || 0) + 1,
          bestStability: Math.max(prev.bestStability || 0, Math.round(stability)),
          bestTrust: Math.max(prev.bestTrust || 0, Math.round(trust)),
          lastAttemptAt: new Date().toISOString(),
        },
      },
    };
    next.badges = evaluateNewBadges(next, get().modules, get().maxCombo);
    saveGameState(next);
    set({ state: next });
    playSfx('clear', cur.settings.soundEnabled, cur.settings.hapticsEnabled);
    get().pushToast(`+${xpGain} XP · Case logged!`, 'ok');
    scheduleCloudPush(get().syncCloudNow);
  },

  recordModuleCleared: (moduleId, pct) => {
    const cur = get().state;
    const prev = cur.progress[moduleId] || {};
    const xpGain = pct >= 80 ? 75 : 20;
    let next = touchDailyAndStreak(cur, moduleId, pct >= 80 ? moduleId : undefined, xpGain);
    next = {
      ...next,
      progress: {
        ...next.progress,
        [moduleId]: {
          ...prev,
          cleared: prev.cleared || pct >= 80,
          bestPct: Math.max(prev.bestPct || 0, pct),
          lastAttemptAt: new Date().toISOString(),
        },
      },
    };
    const oldBadgeCount = cur.badges.length;
    next.badges = evaluateNewBadges(next, get().modules, get().maxCombo);
    saveGameState(next);
    set({ state: next });
    if (pct >= 80) {
      playSfx('clear', cur.settings.soundEnabled, cur.settings.hapticsEnabled);
      get().pushToast(
        next.badges.length > oldBadgeCount ? `+${xpGain} XP · Module Cleared + New Badge! 🏆` : `+${xpGain} XP · Module Cleared!`,
        'ok'
      );
    }
    scheduleCloudPush(get().syncCloudNow);
  },

  recordDrillResult: (drill, ok, xpBase = 15) => {
    const cur = get().state;
    const prev = cur.progress[drill.id] || {};
    const now = Date.now();
    const nextCombo = ok ? get().sessionCombo + 1 : 0;
    const nextMaxCombo = Math.max(get().maxCombo, nextCombo);
    const comboBonus = ok && nextCombo >= 3 ? Math.min(20, (nextCombo - 2) * 5) : 0;
    const xpGain = ok ? xpBase + comboBonus : 3;

    let redTagged = prev.redTagged || false;
    let correctStreak = prev.correctStreak || 0;
    let mastered = prev.mastered || false;
    let nextReviewAt: string | null = prev.nextReviewAt ?? null;

    if (ok) {
      correctStreak += 1;
      if (redTagged) {
        if (correctStreak >= 2) {
          redTagged = false;
          mastered = true;
          nextReviewAt = null;
        } else {
          // 1st due hit -> +3 days
          nextReviewAt = new Date(now + 3 * 86400000).toISOString();
        }
      } else if (correctStreak >= 1) {
        mastered = true;
      }
    } else {
      // Missed -> Red-Tag queue due +1 day
      correctStreak = 0;
      redTagged = true;
      mastered = false;
      nextReviewAt = new Date(now + 86400000).toISOString();
    }

    let next = touchDailyAndStreak(cur, drill.moduleId, undefined, xpGain);
    next = {
      ...next,
      progress: {
        ...next.progress,
        [drill.id]: {
          ...prev,
          attempts: (prev.attempts || 0) + 1,
          correctStreak,
          redTagged,
          mastered,
          nextReviewAt,
          lastAttemptAt: new Date().toISOString(),
        },
      },
    };
    const oldLv = getRankInfo(cur.xp || 0).level;
    const oldBadgeCount = cur.badges.length;
    next.badges = evaluateNewBadges(next, get().modules, nextMaxCombo);
    saveGameState(next);
    set({ state: next, sessionCombo: nextCombo, maxCombo: nextMaxCombo });
    playSfx(ok ? 'correct' : 'wrong', cur.settings.soundEnabled, cur.settings.hapticsEnabled);
    const newRank = getRankInfo(next.xp || 0);
    if (newRank.level > oldLv) {
      playSfx('clear', cur.settings.soundEnabled, cur.settings.hapticsEnabled);
      get().pushToast(`PROMOTED! ${newRank.current.icon} ${newRank.current.tierLabel} · ${newRank.current.name} (Lv.${newRank.level})`, 'ok');
    } else if (next.badges.length > oldBadgeCount) {
      get().pushToast('New Residency Badge Unlocked! 🏆', 'ok');
    } else if (ok && nextCombo === 5) {
      get().pushToast('5x Streak Combo! ⚡', 'ok');
    }
    scheduleCloudPush(get().syncCloudNow);
  },

  addShiftRecord: (record) => {
    const cur = get().state;
    const entry: ShiftRecord = {
      ...record,
      id: `shift-${Date.now()}`,
      date: new Date().toISOString(),
    };
    let next = touchDailyAndStreak(cur, undefined, undefined, record.xpEarned);
    next = {
      ...next,
      shiftHistory: [entry, ...next.shiftHistory].slice(0, 50),
    };
    next.badges = evaluateNewBadges(next, get().modules, get().maxCombo);
    saveGameState(next);
    set({ state: next });
    scheduleCloudPush(get().syncCloudNow);
  },

  addCustomVideo: (video) => {
    const cur = get().state;
    const next = { ...cur, customVideos: [video, ...cur.customVideos] };
    saveGameState(next);
    set({ state: next });
    get().pushToast('Video added to your library', 'ok');
    scheduleCloudPush(get().syncCloudNow);
  },

  removeCustomVideo: (id) => {
    const cur = get().state;
    const next = { ...cur, customVideos: cur.customVideos.filter((v) => v.id !== id) };
    saveGameState(next);
    set({ state: next });
    scheduleCloudPush(get().syncCloudNow);
  },

  addParkingNote: (text, moduleId) => {
    const trimmed = text.trim();
    if (!trimmed) return;
    const cur = get().state;
    const next = {
      ...cur,
      parkingLot: [
        { id: `note-${Date.now()}`, text: trimmed, createdAt: new Date().toISOString(), moduleId },
        ...cur.parkingLot,
      ],
    };
    saveGameState(next);
    set({ state: next });
    get().pushToast('Parked for later review', 'info');
    scheduleCloudPush(get().syncCloudNow);
  },

  removeParkingNote: (id) => {
    const cur = get().state;
    const next = { ...cur, parkingLot: cur.parkingLot.filter((n) => n.id !== id) };
    saveGameState(next);
    set({ state: next });
    scheduleCloudPush(get().syncCloudNow);
  },

  applySaveImport: (payload, mode) => {
    const next = importSavePayload(get().state, payload, mode);
    next.badges = evaluateNewBadges(next, get().modules, get().maxCombo);
    applyThemeClass(next.settings.theme);
    saveGameState(next);
    set({ state: next });
    playSfx('clear', next.settings.soundEnabled, next.settings.hapticsEnabled);
    const total = Object.keys(next.progress).length;
    const mastered = Object.values(next.progress).filter((p) => p?.mastered).length;
    get().pushToast(`Save imported (${mode}): ${total} records, ${mastered} mastered!`, 'ok');
  },

  bumpDay1Log: (skillId, field, delta) => {
    const cur = get().state;
    const prevLog = cur.day1Log?.[skillId] || {
      observed: 0,
      supervised: 0,
      independent: 0,
      trayChecked: [],
    };
    const nextVal = Math.max(0, (prevLog[field] || 0) + delta);
    if (nextVal === prevLog[field]) return;
    const unitXp = field === 'independent' ? 20 : field === 'supervised' ? 15 : 10;
    let next =
      delta > 0
        ? touchDailyAndStreak(cur, undefined, undefined, unitXp)
        : { ...cur, xp: Math.max(0, (cur.xp || 0) - unitXp) };
    next = {
      ...next,
      day1Log: {
        ...(next.day1Log || {}),
        [skillId]: {
          ...prevLog,
          [field]: nextVal,
          lastPracticedAt: new Date().toISOString(),
        },
      },
    };
    saveGameState(next);
    set({ state: next });
    if (delta > 0) {
      playSfx('correct', next.settings.soundEnabled, next.settings.hapticsEnabled);
      get().pushToast(`Logged +1 ${field} (+${unitXp} XP)`, 'ok');
    } else {
      get().pushToast(`Removed 1 ${field} (−${unitXp} XP)`, 'info');
    }
    scheduleCloudPush(get().syncCloudNow);
  },

  toggleDay1TrayItem: (skillId, item) => {
    const cur = get().state;
    const prevLog = cur.day1Log?.[skillId] || {
      observed: 0,
      supervised: 0,
      independent: 0,
      trayChecked: [],
    };
    const setItems = new Set(prevLog.trayChecked || []);
    if (setItems.has(item)) setItems.delete(item);
    else setItems.add(item);
    const next: GameState = {
      ...cur,
      day1Log: {
        ...(cur.day1Log || {}),
        [skillId]: { ...prevLog, trayChecked: Array.from(setItems) },
      },
    };
    saveGameState(next);
    set({ state: next });
    scheduleCloudPush(get().syncCloudNow);
  },

  resetDay1Tray: (skillId) => {
    const cur = get().state;
    const prevLog = cur.day1Log?.[skillId];
    if (!prevLog) return;
    const next: GameState = {
      ...cur,
      day1Log: {
        ...(cur.day1Log || {}),
        [skillId]: { ...prevLog, trayChecked: [] },
      },
    };
    saveGameState(next);
    set({ state: next });
    scheduleCloudPush(get().syncCloudNow);
  },

  resetCombo: () => set({ sessionCombo: 0 }),

  resetAllProgress: () => {
    localStorage.removeItem(STATE_KEY);
    const fresh = loadGameState();
    applyThemeClass(fresh.settings.theme);
    set({ state: fresh, sessionCombo: 0, maxCombo: 0, activeModuleId: null });
    get().pushToast('Progress reset', 'warn');
  },
}));
