import type { ModuleDef, VideoEntry } from '@/types/schema';

/**
 * Extra verified clinical briefing photos added inside JR1 Surgery Quest
 * beyond the latest synced old app (jr1-night-duty commit 29edb2d).
 * Text/questions across all 12 legacy packs are at exact parity with 29edb2d.
 */
export const LEGACY_EXTRA_PHOTOS: Record<string, number> = {
  'skill-id-debride': 1,
  'skill-suturing-knots': 2,
  'gs-shock-resus': 1,
  'psm-bmw-pep': 1,
  'reg-jh-cg-malaria-scd': 1,
  'ortho-compartment-open-fx': 1,
  'prep-ali-rutherford': 1,
  'prep-thyroid-bethesda': 1,
  'prep-hernia-jaundice-viva': 1,
};

export interface LegacyUpdateInfo {
  extraPhotos: number;
  videoCount: number;
  summary: string;
}

export function getLegacyUpdateInfo(mod: ModuleDef, videos: VideoEntry[]): LegacyUpdateInfo | null {
  if (mod.origin !== 'legacy') return null;
  const extraPhotos = LEGACY_EXTRA_PHOTOS[mod.id] ?? 0;
  const videoCount = videos.filter((v) => v.moduleIds.includes(mod.id)).length;
  if (extraPhotos === 0 && videoCount === 0) return null;

  const parts: string[] = [];
  if (extraPhotos > 0) parts.push(`+${extraPhotos} photo${extraPhotos === 1 ? '' : 's'}`);
  if (videoCount > 0) parts.push(`+${videoCount} video${videoCount === 1 ? '' : 's'}`);
  return {
    extraPhotos,
    videoCount,
    summary: `Updated beyond old app: ${parts.join(' · ')}`,
  };
}
