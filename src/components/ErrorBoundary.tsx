import { Component, type ReactNode } from 'react';
import { AlertTriangle, RotateCcw } from 'lucide-react';

interface Props {
  children: ReactNode;
}
interface State {
  error: Error | null;
}

export class ErrorBoundary extends Component<Props, State> {
  state: State = { error: null };

  static getDerivedStateFromError(error: Error): State {
    return { error };
  }

  render() {
    if (this.state.error) {
      return (
        <div className="min-h-screen flex items-center justify-center p-6 bg-[var(--bg)] text-[var(--text)]">
          <div className="card-surface rounded-2xl p-6 max-w-md w-full space-y-3 border-rose-500/40 text-center">
            <AlertTriangle className="w-10 h-10 text-rose-400 mx-auto" />
            <h1 className="text-lg font-black">Something went wrong</h1>
            <p className="text-xs text-[var(--text-muted)] font-mono break-words">
              {this.state.error.message}
            </p>
            <button
              type="button"
              onClick={() => window.location.reload()}
              className="px-4 py-2 rounded-xl bg-[var(--accent)] text-white dark:text-slate-950 font-bold text-sm inline-flex items-center gap-1.5"
            >
              <RotateCcw className="w-4 h-4" /> Reload App
            </button>
          </div>
        </div>
      );
    }
    return this.props.children;
  }
}
