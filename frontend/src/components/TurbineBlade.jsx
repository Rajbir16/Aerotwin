import { Component, Suspense, useMemo } from 'react';
import { Canvas } from '@react-three/fiber';
import { ContactShadows, Grid, OrbitControls } from '@react-three/drei';
import * as THREE from 'three';

// Smooth airfoil-like loft, deliberately illustrative and not engineering CAD.
export function createBladeGeometry() {
  const sections = 48, around = 48, vertices = [], indices = [];
  for (let i = 0; i <= sections; i += 1) {
    const u = i / sections;
    const chord = 0.92 * (1 - 0.72 * u) + 0.12;
    const thickness = 0.13 * (1 - 0.65 * u) + 0.018;
    const twist = -0.48 * u;
    const sweep = 0.22 * Math.sin(u * Math.PI * 0.72);
    for (let j = 0; j <= around; j += 1) {
      const a = (j / around) * Math.PI * 2;
      const localX = Math.cos(a) * chord * 0.5;
      const localY = Math.sin(a) * thickness * 0.5;
      vertices.push(localX * Math.cos(twist) - localY * Math.sin(twist) + sweep, u * 3.8 - 1.9, localX * Math.sin(twist) + localY * Math.cos(twist));
      if (i < sections && j < around) {
        const p = i * (around + 1) + j;
        indices.push(p, p + around + 1, p + 1, p + 1, p + around + 1, p + around + 2);
      }
    }
  }
  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute('position', new THREE.Float32BufferAttribute(vertices, 3));
  geometry.setIndex(indices); geometry.computeVertexNormals(); geometry.center();
  return geometry;
}

function BladeModel() {
  const geometry = useMemo(createBladeGeometry, []);
  return <mesh geometry={geometry} castShadow receiveShadow rotation={[0.08, 0.05, -0.12]}>
    <meshStandardMaterial color="#96b9d0" metalness={0.82} roughness={0.27} side={THREE.DoubleSide} />
  </mesh>;
}

class RenderBoundary extends Component {
  constructor(props) { super(props); this.state = { failed: false }; }
  static getDerivedStateFromError() { return { failed: true }; }
  componentDidCatch(error) { console.error('3D viewport could not render:', error); }
  render() { return this.state.failed ? <div className="render-fallback">3D viewport unavailable in this browser.</div> : this.props.children; }
}

export default function TurbineBlade() {
  return <RenderBoundary><Canvas fallback={<div className="render-fallback">WebGL is unavailable; the dashboard is still active.</div>} shadows camera={{ position: [4.4, 3.1, 5.8], fov: 38 }} dpr={[1, 1.8]} gl={{ antialias: true }}>
    <color attach="background" args={['#0b1420']} /><ambientLight intensity={0.7} />
    <directionalLight position={[4, 6, 4]} intensity={2.3} castShadow shadow-mapSize={[1024, 1024]} />
    <pointLight position={[-4, 1, -3]} intensity={1.1} color="#4d92c6" />
    <Suspense fallback={null}><BladeModel /><ContactShadows position={[0, -1.32, 0]} opacity={0.35} scale={7} blur={2.8} far={3} /></Suspense>
    <Grid position={[0, -1.35, 0]} args={[12, 12]} cellSize={0.5} cellThickness={0.45} cellColor="#20354a" sectionSize={2} sectionThickness={0.75} sectionColor="#34516a" fadeDistance={14} infiniteGrid />
    <OrbitControls makeDefault enableDamping dampingFactor={0.08} minDistance={3} maxDistance={12} target={[0, 0, 0]} />
  </Canvas></RenderBoundary>;
}
