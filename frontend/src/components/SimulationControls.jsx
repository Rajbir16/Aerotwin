import { useEffect, useState } from 'react';
import { Pause, Play, RotateCcw, SlidersHorizontal } from 'lucide-react';

export default function SimulationControls({ time, onTimeChange }) {
  const [playing, setPlaying] = useState(false);
  useEffect(() => {
    if (!playing) return undefined;
    const timer = window.setInterval(() => onTimeChange((current) => current >= 10 ? 0 : Math.min(10, current + 0.1)), 100);
    return () => window.clearInterval(timer);
  }, [playing, onTimeChange]);
  return <section className="panel controls-panel"><div className="controls-title"><span className="panel-icon"><SlidersHorizontal size={16}/></span><div><p className="eyebrow">TIMELINE</p><h2>Simulation controls</h2></div></div>
    <div className="timeline"><div className="timeline-readout"><span>TIME POSITION</span><strong>{time.toFixed(1)} <small>/ 10.0 sec</small></strong></div>
      <div className="slider-wrap"><input aria-label="Simulation time from 0 to 10 seconds" type="range" min="0" max="10" step="0.1" value={time} style={{ '--range-progress': `${time * 10}%` }} onChange={(event) => onTimeChange(Number(event.target.value))}/><div className="ticks"><span>0s</span><span>2s</span><span>4s</span><span>6s</span><span>8s</span><span>10s</span></div></div>
      <div className="transport"><button className="play-button" onClick={() => setPlaying((value) => !value)} aria-label={playing ? 'Pause timeline' : 'Play timeline'}>{playing ? <Pause size={16} fill="currentColor"/> : <Play size={16} fill="currentColor"/>}</button><button className="reset-button" onClick={() => { setPlaying(false); onTimeChange(0); }} aria-label="Reset timeline"><RotateCcw size={15}/></button></div>
    </div><p className="placeholder-note"><span/> Timeline is a visualization placeholder; it does not update temperature predictions.</p>
  </section>;
}
