import type { AbbreviationEntry, GameState, ModuleDef } from '@/types/schema';

export function safeUrl(url?: string): string | null {
  if (!url) return null;
  const trimmed = url.trim();
  if (trimmed.startsWith('./') || trimmed.startsWith('/') || trimmed.startsWith('https://') || trimmed.startsWith('http://')) {
    return trimmed;
  }
  return null;
}

export function extractYouTubeId(url: string): string | null {
  const s = url.trim();
  if (/^[a-zA-Z0-9_-]{11}$/.test(s)) return s;
  const m =
    s.match(/(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/|youtube-nocookie\.com\/embed\/)([a-zA-Z0-9_-]{11})/) ||
    s.match(/youtube\.com\/shorts\/([a-zA-Z0-9_-]{11})/);
  return m ? m[1] : null;
}

export function sanitizeSvg(raw: string): string {
  if (!raw || typeof window === 'undefined') return '';
  try {
    const parser = new DOMParser();
    const doc = parser.parseFromString(raw, 'image/svg+xml');
    if (doc.querySelector('parsererror')) return '';
    doc.querySelectorAll('script, foreignObject, iframe, object, embed, image').forEach((el) => el.remove());
    doc.querySelectorAll('*').forEach((el) => {
      for (const attr of Array.from(el.attributes)) {
        if (attr.name.toLowerCase().startsWith('on')) el.removeAttribute(attr.name);
        if ((attr.name === 'href' || attr.name === 'xlink:href') && /^\s*(javascript|data|vbscript):/i.test(attr.value)) {
          el.removeAttribute(attr.name);
        }
      }
    });
    return doc.documentElement.outerHTML;
  } catch {
    return '';
  }
}

export function formatInlineMarkdown(text?: string): string {
  if (!text) return '';
  // Normalize pre-encoded HTML entities from legacy JSON so they don't double-escape (&lt; -> &amp;lt;)
  const decoded = text
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&amp;/g, '&')
    .replace(/&quot;/g, '"');
  const escaped = decoded
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;');
  return escaped
    .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
    .replace(/(?<!\*)\*([^*]+?)\*(?!\*)/g, '<em>$1</em>')
    .replace(/`([^`]+)`/g, '<code class="px-1 py-0.5 rounded bg-black/15 dark:bg-white/10 text-[0.9em]">$1</code>')
    .replace(/\n/g, '<br/>');
}

export interface RankTier {
  name: string;
  tierLabel: string;
  minXp: number;
  color: string;
  glow: string;
  icon: string;
  tagline: string;
}

export const RANKS: RankTier[] = [
  {
    name: 'Intern',
    tierLabel: 'BRONZE',
    minXp: 0,
    color: '#cd7f32',
    glow: 'rgba(205, 127, 50, 0.35)',
    icon: '🩺',
    tagline: 'Day-1 scrubs, learning where the crash cart lives.',
  },
  {
    name: 'Casualty Rookie',
    tierLabel: 'SILVER',
    minXp: 250,
    color: '#cbd5e1',
    glow: 'rgba(203, 213, 225, 0.35)',
    icon: '🚑',
    tagline: 'Handles PIVs, ABGs, and basic ER triage without panic.',
  },
  {
    name: 'Duty JR1',
    tierLabel: 'GOLD',
    minXp: 700,
    color: '#fbbf24',
    glow: 'rgba(251, 191, 36, 0.35)',
    icon: '🩻',
    tagline: 'Reads acute AXRs/CXRs fast & survives 3 AM calls.',
  },
  {
    name: 'Sharp JR1',
    tierLabel: 'PLATINUM',
    minXp: 1400,
    color: '#38bdf8',
    glow: 'rgba(56, 189, 248, 0.38)',
    icon: '⚡',
    tagline: 'Senior Reg trusts your assessments & bedside procedures.',
  },
  {
    name: 'Senior Reg Ready',
    tierLabel: 'DIAMOND',
    minXp: 2400,
    color: '#818cf8',
    glow: 'rgba(129, 140, 248, 0.4)',
    icon: '💎',
    tagline: 'Commands trauma bays, ICUs & unstable acute abdomens.',
  },
  {
    name: 'Chief Resident',
    tierLabel: 'CROWN',
    minXp: 3800,
    color: '#f472b6',
    glow: 'rgba(244, 114, 182, 0.4)',
    icon: '👑',
    tagline: 'Leads ward rounds, runs OT lists & nails viva traps.',
  },
  {
    name: 'Attending Ace',
    tierLabel: 'ACE',
    minXp: 5600,
    color: '#fb7185',
    glow: 'rgba(251, 113, 133, 0.42)',
    icon: '🔥',
    tagline: 'Rare instinct, calm under crisis, textbook precision.',
  },
  {
    name: 'Surgical Conqueror',
    tierLabel: 'CONQUEROR',
    minXp: 8000,
    color: '#facc15',
    glow: 'rgba(250, 204, 21, 0.5)',
    icon: '🏆',
    tagline: 'Apex tier — General Surgery & Night Duty fully mastered.',
  },
];

export const XP_RULES = [
  { action: 'Read a Briefing Card', xp: '+15 XP' },
  { action: 'Correct MCQ / Flashcard / Sequence / Loadout', xp: '+15 XP' },
  { action: 'Correct Image Spotter', xp: '+20 XP' },
  { action: 'Red-Tag Boss Item Hit', xp: '+22 XP' },
  { action: 'Pass Viva / OSCE or Lab Interpreter', xp: '+25 XP' },
  { action: 'Combo Streak Bonus (3x+)', xp: '+5 to +20 XP' },
  { action: 'Complete Branching Clinical Case', xp: '+25 / +50 XP' },
  { action: 'Clear Module Test (≥80%)', xp: '+75 XP' },
  { action: 'Day 1 Logbook (Observed / Supervised / Independent)', xp: '+10 / +15 / +20 XP' },
  { action: 'Finish Night Shift (Grade S)', xp: '+25/drill + Grade Bonus' },
];

export function getRankInfo(xp: number) {
  let idx = 0;
  for (let i = 0; i < RANKS.length; i++) {
    if (xp >= RANKS[i].minXp) idx = i;
  }
  const current = RANKS[idx];
  const next = RANKS[idx + 1] || null;
  const pct = next
    ? Math.min(100, Math.max(0, Math.round(((xp - current.minXp) / (next.minXp - current.minXp)) * 100)))
    : 100;
  return { current, next, pct, level: idx + 1 };
}

export interface BadgeDef {
  id: string;
  title: string;
  icon: string;
  desc: string;
}

export const BADGES: BadgeDef[] = [
  { id: 'first_blood', title: 'First Shift', icon: '🌙', desc: 'Complete your first Night Shift session' },
  { id: 'skills_lab', title: 'Hands Ready', icon: '🧤', desc: 'Clear all 6 Day-1 Skills Lab modules' },
  { id: 'trauma_bay', title: 'Trauma Bay Clear', icon: '🚨', desc: 'Master Trauma xABCDE & Shock Resuscitation' },
  { id: 'master_25', title: '25 Mastered', icon: '🎯', desc: 'Master 25 drill items' },
  { id: 'master_100', title: 'Century Club', icon: '💯', desc: 'Master 100 drill items' },
  { id: 'streak_3', title: '3-Night Streak', icon: '🔥', desc: 'Study 3 consecutive days' },
  { id: 'streak_7', title: 'Iron Resident', icon: '🛡️', desc: 'Study 7 consecutive days' },
  { id: 'combo_5', title: 'Unstoppable', icon: '⚡', desc: 'Hit a 5x correct combo in a session' },
  { id: 'spotter_ace', title: 'Radiology Eye', icon: '👁️', desc: 'Ace 10+ Image Spotters' },
  { id: 'new_explorer', title: 'Core Explorer', icon: '🧭', desc: 'Complete a drill in a New Core Surgery module' },
  { id: 'zero_redtag', title: 'Clean Board', icon: '✅', desc: 'Clear all due Red-Tag items' },
];

export function computeLegacyXpEstimate(state: GameState): number {
  const mastered = Object.values(state.progress).filter((p) => p?.mastered).length;
  const read = Object.values(state.progress).filter((p) => p?.read).length;
  const cases = Object.values(state.progress).filter((p) => p?.completed).length;
  const cleared = new Set<string>();
  Object.values(state.dailyLog || {}).forEach((d) => (d.modulesCleared || []).forEach((m) => cleared.add(m)));
  return mastered * 12 + read * 8 + cases * 35 + cleared.size * 60;
}

export function getModuleStats(mod: ModuleDef, progress: GameState['progress']) {
  const briefings = mod.briefing || [];
  const briefingsRead = briefings.filter((b) => progress[b.id]?.read).length;
  const drills = (mod.drills || []).filter((d) => !d.deprecated);
  const masteredCount = drills.filter((d) => progress[d.id]?.mastered).length;
  const redTagCount = drills.filter((d) => progress[d.id]?.redTagged).length;
  const casesCompleted = (mod.cases || []).filter((c) => progress[c.id]?.completed).length;
  const modCleared = Boolean(progress[mod.id]?.cleared);
  const totalParts = briefings.length + drills.length + (mod.cases?.length || 0);
  const doneParts = briefingsRead + masteredCount + casesCompleted;
  const pct = totalParts > 0 ? Math.round((doneParts / totalParts) * 100) : 0;
  return {
    briefingsTotal: briefings.length,
    briefingsRead,
    drillsTotal: drills.length,
    masteredCount,
    redTagCount,
    casesTotal: mod.cases?.length || 0,
    casesCompleted,
    modCleared,
    pct,
  };
}

export function todayIsoDate(): string {
  const now = new Date();
  const y = now.getFullYear();
  const m = String(now.getMonth() + 1).padStart(2, '0');
  const d = String(now.getDate()).padStart(2, '0');
  return `${y}-${m}-${d}`;
}

export function findMatchingAbbreviations(
  text: string,
  allAbbrs: AbbreviationEntry[]
): AbbreviationEntry[] {
  if (!text || !allAbbrs.length) return [];
  const found: AbbreviationEntry[] = [];
  const seen = new Set<string>();
  for (const entry of allAbbrs) {
    if (seen.has(entry.term)) continue;
    const escaped = entry.term.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    const re = new RegExp(`(?<![A-Za-z0-9])${escaped}(?![A-Za-z0-9])`);
    if (re.test(text)) {
      found.push(entry);
      seen.add(entry.term);
    }
  }
  return found.slice(0, 14);
}

/**
 * Strictly validates an 11-char YouTube video ID and builds an Android intent URI
 * targeting YouTube Morphe (app.morphe.android.youtube), with graceful fallback
 * to the standard YouTube watch URL if Morphe isn't installed.
 */
export function getYouTubeMorpheIntentUrl(youtubeId: string | undefined | null): string | null {
  if (!youtubeId || !/^[A-Za-z0-9_-]{11}$/.test(youtubeId)) return null;
  const fallback = encodeURIComponent(`https://www.youtube.com/watch?v=${youtubeId}`);
  return `intent://www.youtube.com/watch?v=${youtubeId}#Intent;scheme=https;package=app.morphe.android.youtube;S.browser_fallback_url=${fallback};end`;
}
