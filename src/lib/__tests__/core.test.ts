import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { describe, expect, it } from 'vitest';
import {
  defaultGameState,
  importSavePayload,
} from '@/lib/storage';
import {
  findMatchingAbbreviations,
  formatInlineMarkdown,
  getRankInfo,
  getYouTubeMorpheIntentUrl,
  safeUrl,
  todayIsoDate,
} from '@/lib/format';
import {
  isNavSnapshot,
  makeNavSnapshot,
  snapshotsEqual,
} from '@/lib/history';

function readPublicJson<T>(relPath: string): T {
  const full = resolve(process.cwd(), 'public', relPath);
  return JSON.parse(readFileSync(full, 'utf-8')) as T;
}

describe('storage.ts merge & Red-Tag streak invariants', () => {
  it('initializes day1Log as an empty object', () => {
    const s = defaultGameState();
    expect(s.day1Log).toEqual({});
    expect(s.xp).toBe(0);
  });

  it('preserves newer active Red-Tag streak instead of resurrecting stale higher streak', () => {
    const local = defaultGameState();
    local.progress['d1'] = {
      attempts: 3,
      correctStreak: 2,
      mastered: true,
      redTagged: false,
      lastAttemptAt: '2026-12-29T10:00:00.000Z',
    };
    const remote = {
      ...defaultGameState(),
      progress: {
        d1: {
          attempts: 4,
          correctStreak: 0,
          mastered: false,
          redTagged: true,
          lastAttemptAt: '2026-12-30T10:00:00.000Z',
        },
      },
    };
    const merged = importSavePayload(local, remote, 'merge');
    expect(merged.progress['d1'].redTagged).toBe(true);
    expect(merged.progress['d1'].mastered).toBe(false);
    expect(merged.progress['d1'].correctStreak).toBe(0);
    expect(merged.progress['d1'].attempts).toBe(4);
  });

  it('prefers local record when timestamps tie', () => {
    const local = defaultGameState();
    local.progress['tie'] = {
      attempts: 2,
      correctStreak: 1,
      mastered: false,
      redTagged: false,
      lastAttemptAt: '2026-12-30T08:00:00.000Z',
    };
    const incoming = {
      progress: {
        tie: {
          attempts: 1,
          correctStreak: 0,
          mastered: false,
          redTagged: true,
          lastAttemptAt: '2026-12-30T08:00:00.000Z',
        },
      },
    };
    const merged = importSavePayload(local, incoming, 'merge');
    expect(merged.progress['tie'].redTagged).toBe(false);
    expect(merged.progress['tie'].attempts).toBe(2);
  });

  it('merges day1Log counters monotonically and unions checked tray items', () => {
    const local = defaultGameState();
    local.day1Log = {
      'd1-piv-cannula': {
        observed: 2,
        supervised: 1,
        independent: 0,
        trayChecked: ['Tourniquet'],
        lastPracticedAt: '2026-12-29T10:00:00.000Z',
      },
    };
    const incoming = {
      day1Log: {
        'd1-piv-cannula': {
          observed: 1,
          supervised: 3,
          independent: 1,
          trayChecked: ['Tourniquet', 'Gloves'],
          lastPracticedAt: '2026-12-30T10:00:00.000Z',
        },
      },
    };
    const merged = importSavePayload(local, incoming, 'merge');
    expect(merged.day1Log?.['d1-piv-cannula']).toEqual({
      observed: 2,
      supervised: 3,
      independent: 1,
      trayChecked: ['Tourniquet', 'Gloves'],
      lastPracticedAt: '2026-12-30T10:00:00.000Z',
    });
  });

  it('estimates XP when importing a legacy save lacking xp field', () => {
    const local = defaultGameState();
    const legacy = {
      progress: {
        m1: { mastered: true },
        b1: { read: true },
      },
      dailyLog: {
        '2026-12-28': { actions: 2, modulesTouched: ['mod1'], modulesCleared: ['mod1'] },
      },
    };
    const merged = importSavePayload(local, legacy, 'merge');
    expect(merged.xp).toBe(12 + 8 + 60);
  });
});

describe('format.ts utilities', () => {
  it('computes PUBG-style rank tiers accurately', () => {
    expect(getRankInfo(0).current.tierLabel).toBe('BRONZE');
    expect(getRankInfo(1400).current.tierLabel).toBe('PLATINUM');
    expect(getRankInfo(9500).current.tierLabel).toBe('CONQUEROR');
    expect(getRankInfo(9500).pct).toBe(100);
  });

  it('escapes XSS while preserving markdown emphasis and avoiding double-escaping', () => {
    const out = formatInlineMarkdown('<script>alert(1)</script> **bold** *italic* `code` &lt;5.5');
    expect(out).not.toContain('<script>');
    expect(out).toContain('&lt;script&gt;');
    expect(out).toContain('<strong>bold</strong>');
    expect(out).toContain('<em>italic</em>');
    expect(out).toContain('<code');
    expect(out).toContain('&lt;5.5');
    expect(out).not.toContain('&amp;lt;');
  });

  it('blocks unsafe URL schemes and allows safe ones', () => {
    expect(safeUrl('javascript:alert(1)')).toBeNull();
    expect(safeUrl('data:text/html,hi')).toBeNull();
    expect(safeUrl('./images/iv_cannula_colors.webp')).toBe('./images/iv_cannula_colors.webp');
    expect(safeUrl('https://commons.wikimedia.org/wiki/Test')).toBe('https://commons.wikimedia.org/wiki/Test');
  });

  it('returns local YYYY-MM-DD date string', () => {
    expect(todayIsoDate()).toMatch(/^\d{4}-\d{2}-\d{2}$/);
  });

  it('builds safe Android intent URIs for YouTube Morphe and rejects invalid IDs', () => {
    expect(getYouTubeMorpheIntentUrl('HMSTSZVWhMI')).toBe(
      'intent://www.youtube.com/watch?v=HMSTSZVWhMI#Intent;scheme=https;package=app.morphe.android.youtube;S.browser_fallback_url=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3DHMSTSZVWhMI;end'
    );
    expect(getYouTubeMorpheIntentUrl('javascript:alert(1)')).toBeNull();
    expect(getYouTubeMorpheIntentUrl('too-short')).toBeNull();
    expect(getYouTubeMorpheIntentUrl('')).toBeNull();
    expect(getYouTubeMorpheIntentUrl(undefined)).toBeNull();
  });

  it('matches abbreviations on whole word boundaries only', () => {
    const abbrs = [{ term: 'ABG', full: 'Arterial Blood Gas', category: 'Labs/Rad' }];
    expect(findMatchingAbbreviations('Order radial ABG now', abbrs)).toHaveLength(1);
    expect(findMatchingAbbreviations('Schedule CABG surgery', abbrs)).toHaveLength(0);
  });
});

describe('clinical & data regression invariants', () => {
  it('validates abbreviations.json 4-tuples, zero duplicates, categories, and proofread terms', () => {
    const data = readPublicJson<[string, string, string, string][]>('data/abbreviations.json');
    expect(Array.isArray(data)).toBe(true);
    expect(data.length).toBeGreaterThanOrEqual(600);

    const validCats = new Set(['Clinical', 'Labs/Rad', 'Surgery', 'Guidelines', 'Law/Regional']);
    const seen = new Set<string>();
    for (const row of data) {
      expect(Array.isArray(row)).toBe(true);
      expect(row).toHaveLength(4);
      const key = row[0].toLowerCase();
      expect(seen.has(key)).toBe(false);
      seen.add(key);
      expect(validCats.has(row[2])).toBe(true);
    }

    for (const required of ['CLTI', 'FHH', 'CCCR', 'COHb', '4F-PCC', 'RIG', 'TED', 'TIF', 'PAIR', 'PBD', 'WLE', 'F(ab\')2', 'β-hCG', 'α-angle']) {
      expect(seen.has(required.toLowerCase())).toBe(true);
    }
  });

  it('locks down critical clinical proofread fixes', () => {
    const waveA = readPublicJson<{ modules: { drills: { id: string; options: string[]; answerIndex: number }[] }[] }>('data/new/pack_new_atlas_wave_a.json');
    const wpw = waveA.modules.flatMap((m) => m.drills).find((d) => d.id === 'spot-w2-wpw-afib');
    expect(wpw).toBeDefined();
    expect(wpw!.options[1].toLowerCase()).not.toContain('amiodarone');
    expect(wpw!.options[wpw!.answerIndex].toLowerCase()).toContain('amiodarone');

    const inst = readPublicJson<{ instruments: { id: string; vivaTrap: string }[] }>('data/new/instruments.json');
    const trach = inst.instruments.find((i) => i.id === 'inst-tracheostomy');
    expect(trach?.vivaTrap.toLowerCase()).toContain('laryngectomy');

    const day1 = readPublicJson<{ skills: { id: string; gaugePill: string }[] }>('data/new/day1.json');
    const fFoley = day1.skills.find((s) => s.id === 'd1-female-foley');
    expect(fFoley?.gaugePill).toContain('20–24 Fr');

    const pack3c = readPublicJson<{ modules: { drills: { id: string; answerIndex?: number }[] }[] }>('data/legacy/pack3c_pharma_med_crossovers.json');
    const q12 = pack3c.modules.flatMap((m) => m.drills).find((d) => d.id === 'reg-6state-chronic-phrases-q12');
    expect(q12?.answerIndex).toBe(0);

    const genPack = readPublicJson<{ modules: { id: string; drills: unknown[] }[] }>('data/new/pack_new_general_principles.json');
    expect(genPack.modules).toHaveLength(5);
    expect(genPack.modules.reduce((acc, m) => acc + m.drills.length, 0)).toBe(44);

    // v1.2 Organ Specialties packs & branching case coverage
    const orgA = readPublicJson<{ modules: { id: string; cases: unknown[]; drills: unknown[] }[] }>('data/new/pack_new_organ_specialties_a.json');
    const orgB = readPublicJson<{ modules: { id: string; cases: unknown[]; drills: unknown[] }[] }>('data/new/pack_new_organ_specialties_b.json');
    expect(orgA.modules).toHaveLength(5);
    expect(orgB.modules).toHaveLength(5);
    expect(orgA.modules.reduce((acc, m) => acc + m.drills.length, 0)).toBe(40);
    expect(orgB.modules.reduce((acc, m) => acc + m.drills.length, 0)).toBe(40);
    expect(orgA.modules.every((m) => m.cases.length >= 1)).toBe(true);
    expect(orgB.modules.every((m) => m.cases.length >= 1)).toBe(true);

    // Every core, principles, deep & specialty module has at least 1 branching case
    for (const rel of [
      'data/new/pack_new_core_surgery.json',
      'data/new/pack_new_general_principles.json',
      'data/new/pack_new_p4_p6_deep.json',
      'data/new/pack_new_ward_and_specialties.json',
    ]) {
      const pk = readPublicJson<{ modules: { id: string; cases: unknown[] }[] }>(rel);
      expect(pk.modules.every((m) => m.cases.length >= 1), rel).toBe(true);
    }

    // Critical v1.2 abbreviation coverage
    const abbr = readPublicJson<[string, string, string, string][]>('data/abbreviations.json');
    const abbrKeys = new Set(abbr.map((r) => r[0].toLowerCase()));
    for (const term of ['MRND', 'SND', 'OPSI', 'TIPSS', 'NSGCT', 'OSMF', 'GIST', 'TRAM', 'DCS', 'HVPG', 'BDI', 'TURBT', 'CDH', 'HD', 'FDS', 'FDP', 'CEAP', 'TME', 'PAIR']) {
      expect(abbrKeys.has(term.toLowerCase()), term).toBe(true);
    }

    // Hand & Pediatric Surgery Extras pack (Option A finale)
    const hpPack = readPublicJson<{ modules: { id: string; cases: unknown[]; drills: unknown[] }[] }>('data/new/pack_new_hand_peds_extras.json');
    expect(hpPack.modules).toHaveLength(2);
    expect(hpPack.modules.every((m) => m.cases.length >= 1)).toBe(true);
    expect(hpPack.modules.reduce((acc, m) => acc + m.drills.length, 0)).toBe(20);

    // Every single non-atlas New module has >= 7 drills & >= 1 briefing image & 0 unverified sources
    const newReg = readPublicJson<{ packs: { path: string }[] }>('data/new/registry.json');
    const atlasIds = new Set(['mod-new-wave-a-atlas', 'mod-new-waves-bcd-atlas', 'spotter-atlas-core']);
    for (const entry of newReg.packs) {
      const rel = entry.path.replace(/^\.\//, '');
      const pk = readPublicJson<{
        modules: {
          id: string;
          drills: unknown[];
          briefing: { media?: unknown[]; sources?: { verified?: boolean }[] }[];
        }[];
      }>(rel);
      for (const m of pk.modules) {
        const unver = m.briefing.flatMap((b) => b.sources ?? []).filter((s) => !s.verified);
        expect(unver, `unverified sources in ${m.id}`).toHaveLength(0);
        if (!atlasIds.has(m.id)) {
          expect(m.drills.length, `drills in ${m.id}`).toBeGreaterThanOrEqual(7);
          const imgs = m.briefing.reduce((acc, b) => acc + (b.media?.length ?? 0), 0);
          expect(imgs, `briefing images in ${m.id}`).toBeGreaterThanOrEqual(1);
        }
      }
    }

    const videos = readPublicJson<{ videos: { id: string }[] }>('data/new/videos.json');
    expect(videos.videos.length).toBeGreaterThanOrEqual(77);

    // JR1/JR2 Missing & Light Gems pack
    const gems = readPublicJson<{ modules: { id: string; cases: unknown[]; drills: unknown[] }[] }>('data/new/pack_new_jr1_jr2_gems.json');
    expect(gems.modules).toHaveLength(4);
    expect(gems.modules.every((m) => m.cases.length >= 1)).toBe(true);
    expect(gems.modules.reduce((acc, m) => acc + m.drills.length, 0)).toBe(36);

    // Day 1 upgraded to 22 playbooks (incl. Vitals/NEWS2, Trach/ICD/CVC/VAC/LA, OT Hygiene, Gloving, PPE, Checklist, Steth/O2, CBG/TQ/ECG)
    const d1 = readPublicJson<{ skills: { id: string; media?: unknown[]; videoIds?: string[] }[] }>('data/new/day1.json');
    expect(d1.skills).toHaveLength(22);
    for (const reqId of [
      'd1-vitals-news2',
      'd1-trach-icd-care',
      'd1-hand-gloves-antt',
      'd1-ot-scrub-gown',
      'd1-ppe-donning-doffing',
      'd1-ot-checklist-prep',
      'd1-stethoscope-o2-tools',
      'd1-bedside-cbg-ecg-tq',
    ]) {
      expect(d1.skills.some((s) => s.id === reqId), reqId).toBe(true);
    }
    expect(d1.skills.every((s) => (s.media?.length ?? 0) >= 1 && (s.videoIds?.length ?? 0) >= 1)).toBe(true);
  });
});

describe('history.ts unified back-navigation stack', () => {
  it('validates snapshots and detects exact state equality', () => {
    const a = makeNavSnapshot({
      tab: 'day1',
      moduleId: null,
      legendOpen: false,
      calcOpen: false,
      rankModalOpen: false,
      day1SkillId: 'd1-male-foley',
    });
    const b = makeNavSnapshot({
      tab: 'day1',
      moduleId: null,
      legendOpen: false,
      calcOpen: false,
      rankModalOpen: false,
      day1SkillId: 'd1-male-foley',
    });
    const c = makeNavSnapshot({
      tab: 'day1',
      moduleId: null,
      legendOpen: false,
      calcOpen: true,
      rankModalOpen: false,
      day1SkillId: 'd1-male-foley',
    });

    expect(isNavSnapshot(a)).toBe(true);
    expect(isNavSnapshot(null)).toBe(false);
    expect(isNavSnapshot({ jr1AbbrDrawer: true })).toBe(false);
    expect(snapshotsEqual(a, b)).toBe(true);
    expect(snapshotsEqual(a, c)).toBe(false);
  });
});
