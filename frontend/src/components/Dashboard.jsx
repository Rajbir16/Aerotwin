import { lazy, Suspense } from 'react';
import { Box, CircleDot, Cpu, Gauge, Move3d, Thermometer, Timer } from 'lucide-react';
import SimulationControls from './SimulationControls.jsx';
import TemperatureLegend from './TemperatureLegend.jsx';

// Load the WebGL code after the dashboard shell is already visible.
const TurbineBlade = lazy(() => import('./TurbineBlade.jsx'));

const details = [
  { icon: Box, label: 'SPATIAL DOMAIN', value: '3D', note: 'Normalized [0, 1]³' },
  { icon: Move3d, label: 'INPUT VARIABLES', value: 'x, y, z, t', note: 'Space and time' },
  { icon: Thermometer, label: 'OUTPUT VARIABLE', value: 'Temperature', note: 'Kelvin · K' },
  { icon: Cpu, label: 'MODEL STATUS', value: 'Baseline MLP', note: 'Data-trained · Week 1' },
];

export default function Dashboard({ time, onTimeChange }) {
  return <>
    <section className="dashboard-grid">
      <article className="panel viewer-panel"><div className="panel-heading"><div><p className="eyebrow">GEOMETRY VIEWPORT</p><h2>Turbine blade</h2></div><span className="view-tag"><CircleDot size={12}/> PROCEDURAL MODEL</span></div>
        <div className="viewport"><Suspense fallback={<div className="render-fallback">Loading 3D viewport…</div>}><TurbineBlade /></Suspense></div>
        <div className="viewport-foot"><span><span className="status-dot muted"/> Visualization prototype</span><span>DRAG TO ORBIT <i>·</i> SCROLL TO ZOOM</span></div>
      </article>
      <aside className="side-column"><article className="panel info-panel"><div className="panel-heading compact"><div><p className="eyebrow">SIMULATION OVERVIEW</p><h2>System parameters</h2></div><span className="panel-icon"><Gauge size={17}/></span></div>
        <div className="metric-grid">{details.map(({ icon: Icon, label, value, note }) => <div className="metric" key={label}><span className="metric-icon"><Icon size={16}/></span><span className="metric-label">{label}</span><strong>{value}</strong><small>{note}</small></div>)}</div>
        <div className="current-time"><span><Timer size={15}/> SIMULATION TIME</span><strong>{time.toFixed(1)} <small>sec</small></strong></div>
      </article><TemperatureLegend /></aside>
    </section>
    <SimulationControls time={time} onTimeChange={onTimeChange} />
  </>;
}
