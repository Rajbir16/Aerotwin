import { useState } from 'react';
import { Activity, Cpu } from 'lucide-react';
import Dashboard from './components/Dashboard.jsx';

export default function App() {
  const [time, setTime] = useState(0);
  return <main className="shell">
    <header className="topbar"><a className="brand" href="#top"><span className="brand-mark"><Activity size={19} /></span><span>AEROTWIN<small>THERMAL SYSTEMS</small></span></a><div className="top-meta"><span className="status-dot" /> WEEK 1 <i /> FOUNDATION BUILD</div><button className="ghost-button" type="button" title="Baseline model status"><Cpu size={15} /> BASELINE MLP</button></header>
    <section className="intro" id="top"><div><p className="eyebrow">INDUSTRIAL DIGITAL TWIN <span> / </span> THERMAL ANALYSIS</p><h1>AeroTwin <span>—</span> Industrial Digital Twin</h1><p className="subtitle">Physics-Informed Thermal Simulation Environment</p></div><div className="intro-chip"><span className="status-dot" /> SIMULATION STATUS <b>WEEK 1 · FOUNDATION</b></div></section>
    <Dashboard time={time} onTimeChange={setTime} />
    <footer><span>AEROTWIN <i>·</i> SCIENTIFIC ML FOUNDATION</span><span>ANALYTICAL BASELINE <i>·</i> VISUALIZATION PROTOTYPE</span></footer>
  </main>;
}
