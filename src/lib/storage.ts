import type { GameState, UserSettings } from '@/types/schema';
import { computeLegacyXpEstimate } from './format';

export const STATE_KEY = 'jr1_quest_state_v1';
export const API_KEY_STORAGE = 'jr1_local_api_key';

export function defaultSettings(): UserSettings {
  return {
    priorityFilter: 'ALL',
    prepPriorityFilter: 'ALL',
    region: 'INDIA',
    timerEnabled: false,
    soundEnabled: true,
    hapticsEnabled: true,
    dailyTargetEnabled: true,
    dailyTargetModules: 1,
    geminiModel: 'gemini-flash-latest',
    theme: 'dark',
    originFilter: 'all',
  };
}

export function defaultGameState(): GameState {
  return {
    saveSchemaVersion: '1.0',
    lastBackupAt: null,
    firstActivityAt: null,
    lastActivityAt: null,
    installedPacks: {},
    progress: {},
    streak: { days: 0, lastActiveDate: null },
    dailyLog: {},
    parkingLot: [],
    settings: defaultSettings(),
    xp: 0,
    shiftHistory: [],
    badges: [],
    customVideos: [],
    day1Log: {},
    importedFromLegacyAt: null,
  };
}

export function mergeWithDefaults(raw: Partial<GameState> | null | undefined): GameState {
  const base = defaultGameState();
  if (!raw || typeof raw !== 'object') return base;
  const merged: GameState = {
    ...base,
    ...raw,
    installedPacks: { ...(raw.installedPacks || {}) },
    progress: { ...(raw.progress || {}) },
    streak: {
      days: raw.streak?.days ?? 0,
      lastActiveDate: raw.streak?.lastActiveDate ?? null,
    },
    dailyLog: { ...(raw.dailyLog || {}) },
    parkingLot: Array.isArray(raw.parkingLot) ? raw.parkingLot : [],
    settings: {
      ...defaultSettings(),
      ...(raw.settings || {}),
    },
    xp: typeof raw.xp === 'number' ? raw.xp : 0,
    shiftHistory: Array.isArray(raw.shiftHistory) ? raw.shiftHistory : [],
    badges: Array.isArray(raw.badges) ? raw.badges : [],
    customVideos: Array.isArray(raw.customVideos) ? raw.customVideos : [],
    day1Log: raw.day1Log && typeof raw.day1Log === 'object' ? { ...raw.day1Log } : {},
  };
  // Backfill cleared flag inside progress[moduleId] from dailyLog.modulesCleared if missing
  Object.values(merged.dailyLog).forEach((entry) => {
    (entry?.modulesCleared || []).forEach((modId) => {
      if (!merged.progress[modId]) merged.progress[modId] = {};
      merged.progress[modId].cleared = true;
    });
  });
  return merged;
}

export function loadGameState(): GameState {
  try {
    const raw = localStorage.getItem(STATE_KEY);
    if (!raw) return defaultGameState();
    return mergeWithDefaults(JSON.parse(raw));
  } catch {
    return defaultGameState();
  }
}

export function saveGameState(state: GameState): void {
  try {
    localStorage.setItem(STATE_KEY, JSON.stringify(state));
  } catch {
    // storage quota fallback
  }
}

/**
 * Safely imports either a legacy jr1_save.json (v1.0) or a new JR1 Quest save.
 * Never touches jr1_local_api_key.
 */
export function importSavePayload(current: GameState, incoming: Record<string, unknown>, mode: 'merge' | 'replace'): GameState {
  const safeIncoming = mergeWithDefaults(incoming as Partial<GameState>);
  const hadNoXp = typeof incoming.xp !== 'number';
  const importedXp = hadNoXp ? computeLegacyXpEstimate(safeIncoming) : safeIncoming.xp;

  if (mode === 'replace') {
    return {
      ...safeIncoming,
      xp: Math.max(importedXp, 0),
      importedFromLegacyAt: new Date().toISOString(),
    };
  }

  // Merge: keep latest timestamped progress per item ID
  const mergedProgress = { ...current.progress };
  for (const [id, rec] of Object.entries(safeIncoming.progress)) {
    const cur = mergedProgress[id];
    if (!cur) {
      mergedProgress[id] = { ...rec };
      continue;
    }
    const curTs = cur.lastAttemptAt ? Date.parse(cur.lastAttemptAt) : 0;
    const recTs = rec.lastAttemptAt ? Date.parse(rec.lastAttemptAt) : 0;
    const newest = recTs > curTs ? rec : cur;
    const older = recTs > curTs ? cur : rec;
    const combinedMastered = Boolean(newest.mastered || (!newest.redTagged && older.mastered));
    const newerReopenedRedTag = recTs !== curTs && Boolean(newest.redTagged && !newest.mastered);
    mergedProgress[id] = {
      ...older,
      ...newest,
      read: Boolean(cur.read || rec.read),
      completed: Boolean(cur.completed || rec.completed),
      cleared: Boolean(cur.cleared || rec.cleared),
      mastered: combinedMastered,
      redTagged: newest.redTagged ? !combinedMastered : false,
      attempts: Math.max(cur.attempts || 0, rec.attempts || 0),
      correctStreak: newerReopenedRedTag
        ? newest.correctStreak || 0
        : Math.max(cur.correctStreak || 0, rec.correctStreak || 0),
      bestStability: Math.max(cur.bestStability || 0, rec.bestStability || 0),
      bestTrust: Math.max(cur.bestTrust || 0, rec.bestTrust || 0),
    };
  }

  const mergedDailyLog = { ...current.dailyLog };
  for (const [day, entry] of Object.entries(safeIncoming.dailyLog)) {
    const cur = mergedDailyLog[day];
    if (!cur) {
      mergedDailyLog[day] = { ...entry };
    } else {
      mergedDailyLog[day] = {
        actions: Math.max(cur.actions || 0, entry.actions || 0),
        modulesTouched: Array.from(new Set([...(cur.modulesTouched || []), ...(entry.modulesTouched || [])])),
        modulesCleared: Array.from(new Set([...(cur.modulesCleared || []), ...(entry.modulesCleared || [])])),
        xpEarned: Math.max(cur.xpEarned || 0, entry.xpEarned || 0),
      };
    }
  }

  const curDate = current.streak.lastActiveDate || '';
  const incDate = safeIncoming.streak.lastActiveDate || '';
  const mergedStreak =
    incDate > curDate
      ? safeIncoming.streak
      : curDate > incDate
      ? current.streak
      : { days: Math.max(current.streak.days || 0, safeIncoming.streak.days || 0), lastActiveDate: curDate || null };

  const shiftById = new Map<string, (typeof current.shiftHistory)[number]>();
  [...current.shiftHistory, ...safeIncoming.shiftHistory].forEach((sh) => shiftById.set(sh.id, sh));
  const mergedShifts = Array.from(shiftById.values())
    .sort((a, b) => (b.date || '').localeCompare(a.date || ''))
    .slice(0, 50);

  const noteById = new Map<string, (typeof current.parkingLot)[number]>();
  [...current.parkingLot, ...safeIncoming.parkingLot].forEach((n) => noteById.set(n.id, n));

  const mergedDay1Log: NonNullable<GameState['day1Log']> = { ...(current.day1Log || {}) };
  for (const [sid, inc] of Object.entries(safeIncoming.day1Log || {})) {
    const cur = mergedDay1Log[sid];
    if (!cur) {
      mergedDay1Log[sid] = {
        observed: inc.observed || 0,
        supervised: inc.supervised || 0,
        independent: inc.independent || 0,
        trayChecked: Array.isArray(inc.trayChecked) ? [...inc.trayChecked] : [],
        lastPracticedAt: inc.lastPracticedAt,
      };
    } else {
      mergedDay1Log[sid] = {
        observed: Math.max(cur.observed || 0, inc.observed || 0),
        supervised: Math.max(cur.supervised || 0, inc.supervised || 0),
        independent: Math.max(cur.independent || 0, inc.independent || 0),
        trayChecked: Array.from(new Set([...(cur.trayChecked || []), ...(inc.trayChecked || [])])),
        lastPracticedAt:
          (inc.lastPracticedAt || '') > (cur.lastPracticedAt || '')
            ? inc.lastPracticedAt
            : cur.lastPracticedAt,
      };
    }
  }

  return {
    ...current,
    progress: mergedProgress,
    dailyLog: mergedDailyLog,
    installedPacks: { ...current.installedPacks, ...safeIncoming.installedPacks },
    streak: mergedStreak,
    xp: Math.max(current.xp, importedXp),
    badges: Array.from(new Set([...current.badges, ...safeIncoming.badges])),
    shiftHistory: mergedShifts,
    day1Log: mergedDay1Log,
    parkingLot: Array.from(noteById.values()),
    customVideos: [...current.customVideos, ...safeIncoming.customVideos].filter(
      (v, i, arr) => arr.findIndex((x) => x.id === v.id) === i
    ),
    firstActivityAt: [current.firstActivityAt, safeIncoming.firstActivityAt].filter(Boolean).sort()[0] || null,
    lastActivityAt: [current.lastActivityAt, safeIncoming.lastActivityAt].filter(Boolean).sort().pop() || null,
    importedFromLegacyAt: new Date().toISOString(),
  };
}

export function exportSaveDownload(state: GameState): void {
  const payload = {
    ...state,
    lastBackupAt: new Date().toISOString(),
  };
  const blob = new Blob([JSON.stringify(payload, null, 2)], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `jr1_quest_save_${new Date().toISOString().slice(0, 10)}.json`;
  a.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

export async function cacheAllMediaOffline(imageUrls: string[], dataUrls: string[]): Promise<{ cached: number; total: number }> {
  const total = imageUrls.length + dataUrls.length;
  if (!('caches' in window)) return { cached: 0, total };
  const imgCache = await caches.open('jr1-clinical-images-v1');
  const dataCache = await caches.open('jr1-content-packs-v1');
  let cached = 0;

  await Promise.allSettled(
    imageUrls.map(async (u) => {
      try {
        const abs = new URL(u, window.location.href).href;
        const res = await fetch(abs);
        if (res.ok) {
          await imgCache.put(abs, res);
          cached++;
        }
      } catch {
        // ignore individual failure
      }
    })
  );
  await Promise.allSettled(
    dataUrls.map(async (u) => {
      try {
        const abs = new URL(u, window.location.href).href;
        const res = await fetch(abs);
        if (res.ok) {
          await dataCache.put(abs, res);
          cached++;
        }
      } catch {
        // ignore
      }
    })
  );
  return { cached, total };
}

export function getApiKey(): string {
  try {
    return localStorage.getItem(API_KEY_STORAGE) || '';
  } catch {
    return '';
  }
}

export function setApiKey(key: string): void {
  try {
    if (key.trim()) localStorage.setItem(API_KEY_STORAGE, key.trim());
    else localStorage.removeItem(API_KEY_STORAGE);
  } catch {
    // ignore
  }
}
