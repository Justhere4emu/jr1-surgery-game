import type { NavTab } from '@/types/schema';

export interface NavSnapshot {
  jr1Nav: true;
  tab: NavTab;
  moduleId: string | null;
  legendOpen: boolean;
  calcOpen: boolean;
  rankModalOpen: boolean;
  day1SkillId: string | null;
}

export function makeNavSnapshot(partial: Omit<NavSnapshot, 'jr1Nav'>): NavSnapshot {
  return {
    jr1Nav: true,
    tab: partial.tab,
    moduleId: partial.moduleId,
    legendOpen: partial.legendOpen,
    calcOpen: partial.calcOpen,
    rankModalOpen: partial.rankModalOpen,
    day1SkillId: partial.day1SkillId,
  };
}

export function snapshotsEqual(a: NavSnapshot, b: NavSnapshot): boolean {
  return (
    a.tab === b.tab &&
    a.moduleId === b.moduleId &&
    a.legendOpen === b.legendOpen &&
    a.calcOpen === b.calcOpen &&
    a.rankModalOpen === b.rankModalOpen &&
    a.day1SkillId === b.day1SkillId
  );
}

export function isNavSnapshot(raw: unknown): raw is NavSnapshot {
  if (!raw || typeof raw !== 'object') return false;
  const s = raw as Record<string, unknown>;
  return s.jr1Nav === true && typeof s.tab === 'string';
}
