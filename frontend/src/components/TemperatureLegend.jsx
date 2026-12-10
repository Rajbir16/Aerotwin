import { Thermometer } from 'lucide-react';

export default function TemperatureLegend() {
  return <article className="panel legend-panel"><div className="panel-heading compact"><div><p className="eyebrow">THERMAL REFERENCE</p><h2>Temperature scale</h2></div><span className="panel-icon warm"><Thermometer size={16}/></span></div>
    <div className="legend-labels"><span>300 K</span><span>550 K</span><span>800 K</span></div><div className="legend-gradient" role="img" aria-label="Illustrative temperature gradient from 300 to 800 Kelvin"/>
    <p className="legend-note">Reference range for the analytical dataset. The blade geometry does not display live or predicted temperature.</p>
  </article>;
}
