import React, { Component, Suspense, lazy } from 'react';
import { createRoot } from 'react-dom/client';
import './index.css';
import './App.css';

const App = lazy(() => import('./App.jsx'));

class StartupBoundary extends Component {
  state = { error: null };

  static getDerivedStateFromError(error) {
    return { error };
  }

  componentDidCatch(error) {
    console.error('AeroTwin failed to render:', error);
  }

  render() {
    if (this.state.error) {
      return (
        <main className="startup-error" role="alert">
          <p className="eyebrow">AEROTWIN STARTUP</p>
          <h1>The dashboard could not start</h1>
          <p>Check the browser console for the rendering error, then refresh the page.</p>
          <pre>{this.state.error.message}</pre>
        </main>
      );
    }

    return this.props.children;
  }
}

const rootElement = document.getElementById('root');

if (!rootElement) {
  throw new Error('AeroTwin could not mount: #root is missing from index.html');
}

createRoot(rootElement).render(
  <React.StrictMode>
    <StartupBoundary>
      <Suspense fallback={<main className="app-loading">Loading AeroTwin dashboard…</main>}>
        <App />
      </Suspense>
    </StartupBoundary>
  </React.StrictMode>,
);
