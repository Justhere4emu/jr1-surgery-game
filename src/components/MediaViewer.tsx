import { useEffect, useState } from 'react';
import { ZoomIn, X, ExternalLink, Info } from 'lucide-react';
import type { MediaRef, SpotterAnnotation } from '@/types/schema';
import { safeUrl } from '@/lib/format';

interface MediaViewerProps {
  media: MediaRef;
  annotations?: SpotterAnnotation[];
  showAnnotations?: boolean;
  hotspotResult?: { targetX: number; targetY: number; radius: number; clickedX?: number; clickedY?: number; hit?: boolean };
  onImageClickPct?: (xPct: number, yPct: number) => void;
  className?: string;
}

export function MediaViewer({
  media,
  annotations,
  showAnnotations = false,
  hotspotResult,
  onImageClickPct,
  className = '',
}: MediaViewerProps) {
  const [zoomed, setZoomed] = useState(false);
  const src = safeUrl(media.src);
  const attrUrl = safeUrl(media.attributionUrl);

  useEffect(() => {
    if (!zoomed) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === 'Escape') setZoomed(false);
    };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [zoomed]);

  if (!src) {
    return (
      <div className="rounded-xl p-4 border border-[var(--border)] bg-[var(--bg-subtle)] text-xs text-[var(--text-muted)] text-center">
        Blocked unsafe or missing image URL ({media.alt})
      </div>
    );
  }

  const handleClick = (e: React.MouseEvent<HTMLDivElement>) => {
    if (!onImageClickPct) {
      setZoomed(true);
      return;
    }
    const rect = e.currentTarget.getBoundingClientRect();
    const xPct = Math.round(((e.clientX - rect.left) / rect.width) * 1000) / 10;
    const yPct = Math.round(((e.clientY - rect.top) / rect.height) * 1000) / 10;
    onImageClickPct(xPct, yPct);
  };

  return (
    <div className={`rounded-xl overflow-hidden border border-[var(--border)] bg-black/90 ${className}`}>
      <div
        className={`relative select-none flex items-center justify-center ${
          onImageClickPct ? 'cursor-crosshair' : 'cursor-zoom-in'
        }`}
        onClick={handleClick}
      >
        <img
          src={src}
          alt={media.alt}
          loading="lazy"
          draggable={false}
          className={`w-full max-h-[420px] ${
            media.preserveUncropped !== false ? 'object-contain' : 'object-cover'
          } bg-black`}
        />

        {/* Hotspot feedback overlay */}
        {hotspotResult && (
          <svg className="absolute inset-0 w-full h-full pointer-events-none" viewBox="0 0 100 100">
            <circle
              cx={hotspotResult.targetX}
              cy={hotspotResult.targetY}
              r={hotspotResult.radius}
              fill={hotspotResult.hit ? 'rgba(52,211,153,0.22)' : 'rgba(251,191,36,0.22)'}
              stroke={hotspotResult.hit ? '#34d399' : '#fbbf24'}
              strokeWidth="0.9"
            />
            {typeof hotspotResult.clickedX === 'number' && typeof hotspotResult.clickedY === 'number' && (
              <g>
                <circle
                  cx={hotspotResult.clickedX}
                  cy={hotspotResult.clickedY}
                  r="1.8"
                  fill={hotspotResult.hit ? '#34d399' : '#f87171'}
                  stroke="#000"
                  strokeWidth="0.4"
                />
              </g>
            )}
          </svg>
        )}

        {/* Reveal annotation callouts */}
        {showAnnotations &&
          annotations?.map((a, idx) =>
            typeof a.xPct === 'number' && typeof a.yPct === 'number' ? (
              <div
                key={idx}
                className="absolute -translate-x-1/2 -translate-y-1/2 pointer-events-none"
                style={{ left: `${a.xPct}%`, top: `${a.yPct}%` }}
              >
                <div className="px-2 py-0.5 rounded-full bg-amber-400 text-black text-[10px] font-bold shadow-lg border border-black/40 whitespace-nowrap">
                  {idx + 1}. {a.label}
                </div>
              </div>
            ) : null
          )}

        <button
          type="button"
          onClick={(e) => {
            e.stopPropagation();
            setZoomed(true);
          }}
          className="absolute top-2 right-2 p-1.5 rounded-lg bg-black/70 hover:bg-black/90 text-white/90 border border-white/20 backdrop-blur-sm"
          title="Zoom full image"
        >
          <ZoomIn className="w-4 h-4" />
        </button>
      </div>

      {/* Teaching annotation list after reveal */}
      {showAnnotations && annotations && annotations.length > 0 && (
        <div className="px-3 py-2 bg-[#0c1622] border-t border-white/10 space-y-1">
          <div className="text-[11px] font-bold uppercase tracking-wider text-amber-300 flex items-center gap-1.5">
            <Info className="w-3.5 h-3.5" /> Key Findings Overlay
          </div>
          {annotations.map((a, i) => (
            <div key={i} className="text-xs text-slate-200 leading-snug">
              <strong className="text-amber-300">{a.label}:</strong> {a.detail}
            </div>
          ))}
        </div>
      )}

      {/* Attribution footer */}
      <div className="px-3 py-2 bg-[#0a111a] text-[11px] text-slate-300 flex flex-wrap items-center justify-between gap-2 border-t border-white/10">
        <span className="leading-snug flex flex-wrap items-center gap-1.5">
          {media.preserveUncropped !== false && (
            <span className="px-1.5 py-0.5 rounded text-[9.5px] font-bold bg-sky-500/20 text-sky-200 border border-sky-400/25 shrink-0">
              Uncropped
            </span>
          )}
          <span>{media.caption || media.alt}</span>
        </span>
        {(media.sourceName || attrUrl) && (
          <div className="flex items-center gap-2 text-slate-400 shrink-0">
            {media.sourceName && <span>{media.sourceName}</span>}
            {media.license && (
              <span className="px-1.5 py-0.5 rounded bg-white/10 text-[10px]">{media.license}</span>
            )}
            {attrUrl && (
              <a
                href={attrUrl}
                target="_blank"
                rel="noopener noreferrer"
                className="text-sky-300 hover:underline inline-flex items-center gap-0.5"
              >
                Source <ExternalLink className="w-3 h-3" />
              </a>
            )}
          </div>
        )}
      </div>

      {/* Fullscreen Lightbox */}
      {zoomed && (
        <div
          className="fixed inset-0 z-[100] bg-black/95 flex flex-col items-center justify-center p-3"
          onClick={() => setZoomed(false)}
        >
          <button
            type="button"
            onClick={() => setZoomed(false)}
            className="absolute top-4 right-4 p-2 rounded-full bg-white/15 hover:bg-white/25 text-white"
            aria-label="Close zoom"
          >
            <X className="w-6 h-6" />
          </button>
          <img
            src={src}
            alt={media.alt}
            className="max-w-full max-h-[82vh] object-contain"
            onClick={(e) => e.stopPropagation()}
          />
          <p className="mt-3 text-xs text-slate-300 text-center max-w-2xl">
            {media.alt} {media.sourceName ? `— ${media.sourceName}` : ''} {media.license ? `(${media.license})` : ''}
          </p>
        </div>
      )}
    </div>
  );
}
