import type { GameState } from '@/types/schema';

const LEGACY_DB_NAME = 'jr1_night_duty_db';
const LEGACY_DB_VER = 1;
const LEGACY_FALLBACK_KEY = 'jr1_fallback_state';

export const CLOUD_TOKEN_KEY = 'jr1_cloud_token';
export const CLOUD_GIST_ID_KEY = 'jr1_cloud_gist_id';
export const CLOUD_AUTO_KEY = 'jr1_cloud_auto_sync';
const GIST_FILENAME = 'jr1_surgery_quest_save.json';

export interface CloudConfig {
  token: string;
  gistId: string;
  autoSync: boolean;
}

export function getCloudConfig(): CloudConfig {
  try {
    return {
      token: localStorage.getItem(CLOUD_TOKEN_KEY) || '',
      gistId: localStorage.getItem(CLOUD_GIST_ID_KEY) || '',
      autoSync: localStorage.getItem(CLOUD_AUTO_KEY) !== 'false',
    };
  } catch {
    return { token: '', gistId: '', autoSync: true };
  }
}

export function setCloudConfig(patch: Partial<CloudConfig>): CloudConfig {
  const cur = getCloudConfig();
  const next = { ...cur, ...patch };
  try {
    if (next.token.trim()) localStorage.setItem(CLOUD_TOKEN_KEY, next.token.trim());
    else localStorage.removeItem(CLOUD_TOKEN_KEY);

    if (next.gistId.trim()) localStorage.setItem(CLOUD_GIST_ID_KEY, next.gistId.trim());
    else localStorage.removeItem(CLOUD_GIST_ID_KEY);

    localStorage.setItem(CLOUD_AUTO_KEY, next.autoSync ? 'true' : 'false');
  } catch {
    // ignore storage errors
  }
  return next;
}

function openLegacyDb(): Promise<IDBDatabase | null> {
  if (typeof indexedDB === 'undefined') return Promise.resolve(null);
  return new Promise((resolve) => {
    try {
      const req = indexedDB.open(LEGACY_DB_NAME, LEGACY_DB_VER);
      req.onupgradeneeded = (ev) => {
        const db = (ev.target as IDBOpenDBRequest).result;
        if (!db.objectStoreNames.contains('packs')) db.createObjectStore('packs', { keyPath: 'packId' });
        if (!db.objectStoreNames.contains('meta')) db.createObjectStore('meta', { keyPath: 'key' });
      };
      req.onsuccess = () => resolve(req.result);
      req.onerror = () => resolve(null);
    } catch {
      resolve(null);
    }
  });
}

/**
 * Reads Classic JR1 Night Duty progress directly from same-origin IndexedDB
 * (jr1_night_duty_db -> meta['state']) with fallback to jr1_fallback_state.
 */
export async function readClassicAppState(): Promise<Record<string, unknown> | null> {
  const db = await openLegacyDb();
  if (db) {
    try {
      const val = await new Promise<Record<string, unknown> | null>((resolve) => {
        if (!db.objectStoreNames.contains('meta')) {
          resolve(null);
          return;
        }
        const tx = db.transaction('meta', 'readonly');
        const req = tx.objectStore('meta').get('state');
        req.onsuccess = () => {
          const res = req.result as { key?: string; value?: Record<string, unknown> } | undefined;
          resolve(res?.value && typeof res.value === 'object' ? res.value : null);
        };
        req.onerror = () => resolve(null);
      });
      if (val && Object.keys(val).length > 0) {
        db.close();
        return val;
      }
    } catch {
      // fall through
    }
    db.close();
  }

  try {
    const raw = localStorage.getItem(LEGACY_FALLBACK_KEY);
    if (raw) {
      const parsed = JSON.parse(raw);
      if (parsed && typeof parsed === 'object') return parsed as Record<string, unknown>;
    }
  } catch {
    // ignore
  }
  return null;
}

/**
 * Writes a v1.0-compatible save snapshot into the Classic App's IndexedDB + fallback storage.
 * Strips new-app-only fields so Classic JR1 stays cleanly compatible.
 */
export async function writeClassicAppState(state: GameState): Promise<boolean> {
  const legacyPayload = {
    saveSchemaVersion: '1.0',
    lastBackupAt: state.lastBackupAt,
    firstActivityAt: state.firstActivityAt,
    lastActivityAt: state.lastActivityAt || new Date().toISOString(),
    installedPacks: state.installedPacks,
    progress: state.progress,
    streak: state.streak,
    dailyLog: state.dailyLog,
    parkingLot: state.parkingLot,
    settings: {
      priorityFilter: state.settings.priorityFilter || 'ALL',
      prepPriorityFilter: state.settings.prepPriorityFilter || 'ALL',
      region: state.settings.region || 'INDIA',
      timerEnabled: state.settings.timerEnabled,
      soundEnabled: state.settings.soundEnabled,
      dailyTargetEnabled: state.settings.dailyTargetEnabled,
      dailyTargetModules: state.settings.dailyTargetModules,
      geminiModel: state.settings.geminiModel,
    },
  };

  let wrote = false;
  const db = await openLegacyDb();
  if (db) {
    try {
      wrote = await new Promise<boolean>((resolve) => {
        const tx = db.transaction('meta', 'readwrite');
        tx.objectStore('meta').put({ key: 'state', value: legacyPayload });
        tx.oncomplete = () => resolve(true);
        tx.onerror = () => resolve(false);
      });
    } catch {
      wrote = false;
    }
    db.close();
  }

  try {
    localStorage.setItem(LEGACY_FALLBACK_KEY, JSON.stringify(legacyPayload));
    wrote = true;
  } catch {
    // ignore
  }
  return wrote;
}

// =========================================================================
// Secret GitHub Gist Cloud Sync (Private Save, Zero Backend, PC <-> Phone)
// =========================================================================

function gistHeaders(token: string) {
  return {
    Authorization: `Bearer ${token}`,
    Accept: 'application/vnd.github+json',
    'Content-Type': 'application/json',
  };
}

export async function createSecretGist(state: GameState, token: string): Promise<string> {
  const payload = {
    description: 'JR1 Surgery Quest — Private Auto-Sync Cloud Save',
    public: false,
    files: {
      [GIST_FILENAME]: {
        content: JSON.stringify({ ...state, lastBackupAt: new Date().toISOString() }, null, 2),
      },
    },
  };
  const res = await fetch('https://api.github.com/gists', {
    method: 'POST',
    headers: gistHeaders(token),
    body: JSON.stringify(payload),
  });
  if (!res.ok) {
    throw new Error(`GitHub API ${res.status}: check token has Gists Read+Write permission`);
  }
  const data = (await res.json()) as { id: string };
  return data.id;
}

export async function pullFromGist(token: string, gistId: string): Promise<Record<string, unknown> | null> {
  const res = await fetch(`https://api.github.com/gists/${encodeURIComponent(gistId)}`, {
    method: 'GET',
    headers: gistHeaders(token),
    cache: 'no-store',
  });
  if (!res.ok) {
    throw new Error(`Pull failed (HTTP ${res.status})`);
  }
  const data = (await res.json()) as { files?: Record<string, { content?: string; raw_url?: string; truncated?: boolean }> };
  const file = data.files?.[GIST_FILENAME] || Object.values(data.files || {})[0];
  if (!file) return null;
  let content = file.content || '';
  if (file.truncated && file.raw_url) {
    const rawRes = await fetch(file.raw_url, { cache: 'no-store' });
    if (rawRes.ok) content = await rawRes.text();
  }
  if (!content.trim()) return null;
  return JSON.parse(content) as Record<string, unknown>;
}

export async function pushToGist(state: GameState, token: string, gistId: string): Promise<void> {
  const res = await fetch(`https://api.github.com/gists/${encodeURIComponent(gistId)}`, {
    method: 'PATCH',
    headers: gistHeaders(token),
    body: JSON.stringify({
      files: {
        [GIST_FILENAME]: {
          content: JSON.stringify({ ...state, lastBackupAt: new Date().toISOString() }, null, 2),
        },
      },
    }),
  });
  if (!res.ok) {
    throw new Error(`Push failed (HTTP ${res.status})`);
  }
}
