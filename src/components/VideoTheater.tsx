import { useEffect, useMemo, useState } from 'react';
import {
  ExternalLink,
  Layers,
  PlayCircle,
  Plus,
  Trash2,
  X,
} from 'lucide-react';
import { useGameStore } from '@/store/useGameStore';
import type { VideoEntry } from '@/types/schema';
import { extractYouTubeId, getYouTubeMorpheIntentUrl, safeUrl } from '@/lib/format';
import { DrillRenderer } from './DrillRenderer';

export function VideoTheater() {
  const baseVideos = useGameStore((s) => s.videos);
  const customVideos = useGameStore((s) => s.state.customVideos);
  const selectedVideoId = useGameStore((s) => s.selectedVideoId);
  const clearSelectedVideo = useGameStore((s) => s.clearSelectedVideo);
  const addCustomVideo = useGameStore((s) => s.addCustomVideo);
  const removeCustomVideo = useGameStore((s) => s.removeCustomVideo);
  const recordDrillResult = useGameStore((s) => s.recordDrillResult);
  const pushToast = useGameStore((s) => s.pushToast);

  const allVideos = useMemo(() => [...customVideos, ...baseVideos], [customVideos, baseVideos]);
  const categories = useMemo(() => ['All', ...Array.from(new Set(allVideos.map((v) => v.category)))], [allVideos]);

  const [cat, setCat] = useState('All');
  const [selected, setSelected] = useState<VideoEntry | null>(null);
  const [frameIdx, setFrameIdx] = useState(0);
  const [showAdd, setShowAdd] = useState(false);

  useEffect(() => {
    if (selectedVideoId) {
      const target = allVideos.find((v) => v.id === selectedVideoId);
      if (target) {
        setSelected(target);
        setFrameIdx(0);
      }
      clearSelectedVideo();
    }
  }, [selectedVideoId, allVideos, clearSelectedVideo]);

  // Custom video form
  const [vTitle, setVTitle] = useState('');
  const [vUrl, setVUrl] = useState('');
  const [vCat, setVCat] = useState<VideoEntry['category']>('Bedside Skills');

  const filtered = cat === 'All' ? allVideos : allVideos.filter((v) => v.category === cat);

  const openVideo = (v: VideoEntry) => {
    setSelected(v);
    setFrameIdx(0);
  };

  const handleAdd = () => {
    if (!vTitle.trim() || !vUrl.trim()) return;
    const ytId = extractYouTubeId(vUrl);
    const cleanedUrl = ytId ? `https://www.youtube.com/watch?v=${ytId}` : safeUrl(vUrl);
    if (!cleanedUrl || (!cleanedUrl.startsWith('https://') && !cleanedUrl.startsWith('http://'))) {
      pushToast('Please enter a valid http(s):// or YouTube URL', 'danger');
      return;
    }
    const isMp4 = /\.(mp4|webm|mov)(\?|$)/i.test(cleanedUrl);
    const entry: VideoEntry = {
      id: `custom-vid-${Date.now()}`,
      title: vTitle.trim(),
      category: vCat,
      wing: 'Custom Library',
      sourceName: ytId ? 'YouTube Embed' : isMp4 ? 'Direct MP4/WebM' : 'External Link',
      licenseNote: 'User-added educational video',
      accessType: ytId ? 'youtube' : isMp4 ? 'mp4' : 'external-hub',
      youtubeId: ytId || undefined,
      mp4Url: isMp4 ? cleanedUrl : undefined,
      url: cleanedUrl,
      durationLabel: 'Custom',
      moduleIds: [],
      chapters: [],
      storyboard: [],
      custom: true,
    };
    addCustomVideo(entry);
    setVTitle('');
    setVUrl('');
    setShowAdd(false);
    openVideo(entry);
  };

  return (
    <div className="space-y-4 pop-in">
      <div className="card-surface rounded-2xl p-4 flex flex-wrap items-center justify-between gap-3">
        <div>
          <h1 className="text-xl font-black flex items-center gap-2">
            <PlayCircle className="w-5 h-5 text-orange-400" /> Surgical &amp; Procedural Video Theater
          </h1>
          <p className="text-xs text-[var(--text-muted)]">
            Curated official video hubs + offline step-by-step storyboards + decision checkpoints + paste any YouTube/MP4 clip!
          </p>
        </div>
        <button
          type="button"
          onClick={() => setShowAdd((s) => !s)}
          className="px-3.5 py-2 rounded-xl bg-orange-500 text-slate-950 font-bold text-xs inline-flex items-center gap-1.5"
        >
          <Plus className="w-4 h-4" /> Add Video URL
        </button>
      </div>

      {showAdd && (
        <div className="card-surface rounded-2xl p-4 space-y-3 border-orange-500/40">
          <div className="font-bold text-sm">Attach Your Own Video (YouTube, MP4/WebM, or Official Link)</div>
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-2">
            <input
              type="text"
              value={vTitle}
              onChange={(e) => setVTitle(e.target.value)}
              placeholder="Video title (e.g. Lap Chole CVS)"
              className="px-3 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] text-sm"
            />
            <input
              type="text"
              value={vUrl}
              onChange={(e) => setVUrl(e.target.value)}
              placeholder="https://youtube.com/watch?v=... or .mp4"
              className="px-3 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] text-sm"
            />
            <select
              value={vCat}
              onChange={(e) => setVCat(e.target.value as VideoEntry['category'])}
              className="px-3 py-2 rounded-xl bg-[var(--bg-subtle)] border border-[var(--border)] text-sm"
            >
              <option>Bedside Skills</option>
              <option>Trauma &amp; ER</option>
              <option>Laparoscopic &amp; OT</option>
              <option>Ultrasound</option>
              <option>Exam &amp; OSCE</option>
            </select>
          </div>
          <div className="flex gap-2">
            <button type="button" onClick={handleAdd} className="px-4 py-2 rounded-xl bg-orange-500 text-slate-950 font-bold text-xs">
              Save to Theater
            </button>
            <button type="button" onClick={() => setShowAdd(false)} className="px-3 py-2 rounded-xl bg-[var(--bg-subtle)] text-xs font-semibold">
              Cancel
            </button>
          </div>
        </div>
      )}

      {/* Active Player Panel */}
      {selected && (
        <div className="card-surface rounded-2xl overflow-hidden border-orange-500/40 pop-in">
          <div className="p-3.5 bg-[#0a131f] text-white flex items-center justify-between gap-2 border-b border-white/10">
            <div>
              <div className="text-[10px] font-bold uppercase tracking-wider text-orange-300">{selected.category} · {selected.sourceName}</div>
              <div className="font-extrabold text-base">{selected.title}</div>
            </div>
            <button type="button" onClick={() => setSelected(null)} className="p-1.5 rounded-lg bg-white/10 hover:bg-white/20">
              <X className="w-4 h-4" />
            </button>
          </div>

          <div className="p-4 space-y-4">
            {/* Native YouTube embed */}
            {selected.accessType === 'youtube' && selected.youtubeId && (
              <div className="space-y-2">
                <div className="aspect-video rounded-xl overflow-hidden bg-black">
                  <iframe
                    src={`https://www.youtube-nocookie.com/embed/${selected.youtubeId}`}
                    title={selected.title}
                    className="w-full h-full"
                    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
                    allowFullScreen
                  />
                </div>
                {getYouTubeMorpheIntentUrl(selected.youtubeId) && (
                  <a
                    href={getYouTubeMorpheIntentUrl(selected.youtubeId)!}
                    className="sm:hidden w-full py-2.5 px-3 rounded-xl bg-rose-500/15 border border-rose-500/40 text-rose-600 dark:text-rose-300 text-xs font-extrabold inline-flex items-center justify-center gap-1.5 active:scale-[0.99] transition-transform"
                  >
                    <ExternalLink className="w-3.5 h-3.5" /> Open in YouTube Morphe (Ad-Free)
                  </a>
                )}
              </div>
            )}

            {/* Native MP4/WebM player */}
            {selected.accessType === 'mp4' && safeUrl(selected.mp4Url) && (
              <video controls className="w-full rounded-xl bg-black max-h-[420px]" src={safeUrl(selected.mp4Url)!} />
            )}

            {/* Chapters */}
            {selected.chapters && selected.chapters.length > 0 && (
              <div className="rounded-xl p-3 bg-[var(--bg-subtle)] border border-[var(--border)] space-y-1.5">
                <div className="text-[11px] font-bold uppercase tracking-wider text-orange-400">Key Chapters</div>
                {selected.chapters.map((ch, i) => (
                  <div key={i} className="text-xs flex gap-2">
                    <span className="font-mono text-orange-300 shrink-0">{ch.time}</span>
                    <span><strong>{ch.title}:</strong> {ch.note}</span>
                  </div>
                ))}
              </div>
            )}

            {/* Verified External Hub / YouTube Search Launcher */}
            {selected.accessType === 'external-hub' && (
              <div className="rounded-xl p-4 bg-gradient-to-r from-orange-500/15 to-amber-500/10 border border-orange-500/35 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                <div className="space-y-0.5">
                  <div className="text-sm font-bold">Open Verified Surgical Video Library</div>
                  <p className="text-xs text-[var(--text-muted)]">{selected.licenseNote}</p>
                </div>
                <div className="flex flex-wrap gap-2 shrink-0">
                  {safeUrl(selected.url) && (
                    <a
                      href={safeUrl(selected.url)!}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="px-3.5 py-2 rounded-xl bg-orange-500 text-slate-950 font-bold text-xs inline-flex items-center gap-1.5"
                    >
                      Open Source <ExternalLink className="w-3.5 h-3.5" />
                    </a>
                  )}
                  {selected.searchQuery && (
                    <a
                      href={`https://www.youtube.com/results?search_query=${encodeURIComponent(selected.searchQuery)}`}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="px-3.5 py-2 rounded-xl bg-red-500 text-white font-bold text-xs inline-flex items-center gap-1.5"
                    >
                      YouTube Demo <ExternalLink className="w-3.5 h-3.5" />
                    </a>
                  )}
                </div>
              </div>
            )}

            {/* Offline Interactive Storyboard Walkthrough */}
            {selected.storyboard.length > 0 && (
              <div className="space-y-2.5">
                <div className="text-xs font-extrabold uppercase tracking-wider text-[var(--accent)] flex items-center gap-1.5">
                  <Layers className="w-4 h-4" /> Offline Step-by-Step Storyboard ({frameIdx + 1}/{selected.storyboard.length})
                </div>
                {(() => {
                  const frame = selected.storyboard[frameIdx];
                  return (
                    <div className="rounded-xl p-4 bg-[var(--bg-subtle)] border border-[var(--border)] space-y-3">
                      {safeUrl(frame.image) && (
                        <img
                          src={safeUrl(frame.image)!}
                          alt={frame.title}
                          className="w-full max-h-72 object-contain rounded-lg bg-black"
                        />
                      )}
                      <div>
                        <div className="font-extrabold text-sm">
                          Step {frame.step}: {frame.title}
                        </div>
                        <p className="text-sm mt-1 leading-relaxed">{frame.caption}</p>
                        {frame.tip && (
                          <div className="mt-2 text-xs text-amber-500 dark:text-amber-300 font-semibold">
                            💡 Tip: {frame.tip}
                          </div>
                        )}
                      </div>
                      <div className="flex gap-2">
                        <button
                          type="button"
                          disabled={frameIdx === 0}
                          onClick={() => setFrameIdx((i) => i - 1)}
                          className="px-3 py-1.5 rounded-lg bg-black/10 dark:bg-white/10 text-xs font-bold disabled:opacity-30"
                        >
                          ← Prev
                        </button>
                        <button
                          type="button"
                          disabled={frameIdx === selected.storyboard.length - 1}
                          onClick={() => setFrameIdx((i) => i + 1)}
                          className="flex-1 py-1.5 rounded-lg bg-[var(--accent)] text-white dark:text-slate-950 text-xs font-bold disabled:opacity-30"
                        >
                          Next Step →
                        </button>
                      </div>
                    </div>
                  );
                })()}
              </div>
            )}

            {/* Video Decision Checkpoint via real DrillRenderer (earns XP + Red-Tag!) */}
            {selected.checkpoint && (
              <DrillRenderer
                drill={{
                  id: `${selected.id}-checkpoint`,
                  type: 'video_checkpoint',
                  title: selected.title,
                  videoId: selected.id,
                  pauseLabel: 'Key Decision Point',
                  prompt: selected.checkpoint.prompt,
                  options: selected.checkpoint.options,
                  answerIndex: selected.checkpoint.answerIndex,
                  rationale: selected.checkpoint.rationale,
                  origin: 'new',
                }}
                keyPrefix={`vidcp-${selected.id}-`}
                onAnswered={(ok) =>
                  recordDrillResult(
                    {
                      id: `${selected.id}-checkpoint`,
                      type: 'video_checkpoint',
                      title: selected.title,
                      pauseLabel: 'Key Decision Point',
                      prompt: selected.checkpoint!.prompt,
                      options: selected.checkpoint!.options,
                      answerIndex: selected.checkpoint!.answerIndex,
                      rationale: selected.checkpoint!.rationale,
                      origin: 'new',
                    },
                    ok,
                    20
                  )
                }
              />
            )}
          </div>
        </div>
      )}

      {/* Category Filter */}
      <div className="flex flex-wrap gap-1.5">
        {categories.map((c) => (
          <button
            key={c}
            type="button"
            onClick={() => setCat(c)}
            className={`px-3 py-1 rounded-full text-xs font-bold border ${
              cat === c ? 'bg-orange-500 text-slate-950 border-orange-500' : 'bg-[var(--bg-elevated)] border-[var(--border)] text-[var(--text-muted)]'
            }`}
          >
            {c}
          </button>
        ))}
      </div>

      {/* Video Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
        {filtered.map((v) => (
          <div key={v.id} className="card-surface rounded-2xl p-4 flex flex-col justify-between gap-3">
            <div className="space-y-1.5">
              <div className="flex items-center justify-between gap-2">
                <span className="px-2 py-0.5 rounded text-[10px] font-bold bg-orange-500/15 text-orange-400">
                  {v.category}
                </span>
                <span className="text-[11px] font-mono text-[var(--text-muted)]">{v.durationLabel}</span>
              </div>
              <h3 className="font-extrabold text-sm leading-snug">{v.title}</h3>
              <p className="text-[11px] text-[var(--text-muted)]">
                {v.sourceName} {v.storyboard.length > 0 ? `· ${v.storyboard.length} offline steps` : ''}
              </p>
            </div>
            <div className="flex gap-2">
              <button
                type="button"
                onClick={() => openVideo(v)}
                className="flex-1 py-2 rounded-xl bg-[var(--accent-soft)] text-[var(--accent)] font-bold text-xs inline-flex items-center justify-center gap-1.5 hover:opacity-90"
              >
                <PlayCircle className="w-4 h-4" /> Open
              </button>
              {v.custom && (
                <button
                  type="button"
                  onClick={() => removeCustomVideo(v.id)}
                  className="p-2 rounded-xl bg-rose-500/15 text-rose-400 hover:bg-rose-500/25"
                  aria-label="Delete custom video"
                >
                  <Trash2 className="w-4 h-4" />
                </button>
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
