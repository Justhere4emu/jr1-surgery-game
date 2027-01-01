import { useEffect } from 'react';
import { useGameStore } from '@/store/useGameStore';
import { AppShell } from '@/components/AppShell';
import { Dashboard } from '@/components/Dashboard';
import { Day1Hub } from '@/components/Day1Hub';
import { ShiftMode } from '@/components/ShiftMode';
import { SyllabusView } from '@/components/SyllabusView';
import { SpotterArena } from '@/components/SpotterArena';
import { VideoTheater } from '@/components/VideoTheater';
import { VivaBooth } from '@/components/VivaBooth';
import { RedTagQueue } from '@/components/RedTagQueue';
import { SettingsView } from '@/components/SettingsView';
import { LegendDrawer } from '@/components/LegendDrawer';
import { CalcDrawer } from '@/components/CalcDrawer';
import { RankModal } from '@/components/RankModal';

export default function App() {
  const boot = useGameStore((s) => s.boot);
  const loading = useGameStore((s) => s.loading);
  const error = useGameStore((s) => s.error);
  const activeTab = useGameStore((s) => s.activeTab);

  useEffect(() => {
    boot();
    const onPop = (e: PopStateEvent) => {
      useGameStore.getState().syncFromHistory(e.state);
    };
    window.addEventListener('popstate', onPop);
    return () => window.removeEventListener('popstate', onPop);
  }, [boot]);

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center p-6">
        <div className="card-surface rounded-2xl p-6 text-center space-y-2 max-w-xs w-full">
          <div className="w-12 h-12 rounded-2xl bg-gradient-to-br from-sky-500 to-emerald-500 text-slate-950 font-black flex items-center justify-center mx-auto animate-pulse">
            JR1
          </div>
          <div className="font-extrabold text-sm">Booting Night Duty Monitor...</div>
          <div className="text-xs text-[var(--text-muted)]">Loading Surgery packs, images &amp; legend</div>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-screen flex items-center justify-center p-6">
        <div className="card-surface rounded-2xl p-6 text-center space-y-2 max-w-md border-rose-500/40">
          <div className="font-extrabold text-rose-400">Failed to load content</div>
          <div className="text-xs text-[var(--text-muted)]">{error}</div>
        </div>
      </div>
    );
  }

  return (
    <AppShell>
      {activeTab === 'dashboard' && <Dashboard />}
      {activeTab === 'day1' && <Day1Hub />}
      {activeTab === 'shift' && <ShiftMode />}
      {activeTab === 'syllabus' && <SyllabusView />}
      {activeTab === 'spotters' && <SpotterArena />}
      {activeTab === 'videos' && <VideoTheater />}
      {activeTab === 'viva' && <VivaBooth />}
      {activeTab === 'redtag' && <RedTagQueue />}
      {activeTab === 'settings' && <SettingsView />}
      <LegendDrawer />
      <CalcDrawer />
      <RankModal />
    </AppShell>
  );
}
