# AeroTwin — Industrial Digital Twin

AeroTwin is a staged scientific machine learning project for exploring transient temperature fields in turbine blade systems. Week 1 establishes a reproducible mathematical and software foundation: a synthetic analytical heat dataset, a supervised PyTorch baseline, model utilities, and a React/Three.js dashboard prototype.

## Problem and objectives

Industrial thermal systems are complex and expensive to model. The longer-term objective is to combine governing heat-transfer equations, learned models, and a 3D digital twin. Week 1 focuses on a small and verifiable foundation: implement the 3D transient diffusion equation under explicit assumptions, learn its analytical solution from seeded samples, and build a dashboard shell ready for future integration.

## Architecture

- `scientific_ml/` generates analytical data, trains the MLP, predicts temperatures, evaluates held-out data, and plots the analytical field.
- `docs/` records the mathematical derivation and the Week 1 scope.
- `frontend/` is a standalone Vite application with a procedural Three.js blade, overview cards, a temperature reference legend, and a prototype timeline.

## Mathematical foundation

The general transient conduction equation is `ρcp ∂T/∂t = k∇²T + Q`. With constant homogeneous isotropic material properties and no internal source, it reduces to `∂T/∂t = α∇²T`, where `α=k/(ρcp)`. Week 1 uses α=0.01 on normalized space and time and the closed-form field `T=300+500 exp(−3απ²t) sin(πx)sin(πy)sin(πz)`. Assumptions, derivation, and limitations are described in [the Week 1 model note](docs/week1_mathematical_model.md).

## Neural network

The baseline is a PyTorch MLP with inputs `[x,y,z,t]`, four 64-neuron `tanh` hidden layers, and one temperature output. It uses supervised MSE on synthetic analytical data. `TemperaturePINN` is the class name for continuity, but Week 1 does not implement a physics-informed loss or claim that the fitted model obeys the PDE.

## Technology

Python, NumPy, PyTorch, Matplotlib, scikit-learn; React, Vite, Three.js, React Three Fiber, Drei, and Lucide icons.

## Setup and run

### Scientific ML

Use Python 3.10 or newer. From the repository root:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r scientific_ml\requirements.txt
python scientific_ml\train.py
python scientific_ml\evaluate.py
python scientific_ml\visualize.py
python scientific_ml\predict.py 0.5 0.5 0.5 0.2
```

Training defaults to 500 epochs and saves its checkpoint, training history, and loss chart in `scientific_ml/outputs/`. Evaluation uses the same deterministic 80/20 split and writes metrics JSON and an analytical/prediction/error plot. For a quick smoke run, use `python scientific_ml\train.py --epochs 5`.

### Dashboard

Install Node.js 18 or newer, then run:

```powershell
cd frontend
npm install
npm run dev
```

Create a production bundle with `npm run build`. The geometry is an illustrative smooth procedural loft, not engineering CAD. Orbit, pan, zoom, and the local play/pause timeline are interactive. The timeline does not drive temperature predictions and the geometry is not thermally colored by the model.

## Project structure

```text
scientific_ml/  dataset, model, train/predict/evaluate/visualize utilities
frontend/       Vite app, dashboard components, Three.js prototype
docs/           mathematical model and Week 1 scope
```

## Week 1 achievements

- Seeded generation and validation of 12,000 float32 analytical samples.
- Four-hidden-layer supervised PyTorch baseline and reproducible train/validation split.
- Checkpoint loading, batched coordinate prediction, held-out regression metrics, and plots.
- Analytical heatmap and selected-location time evolution plots.
- Responsive dashboard foundation and procedural, orbitable 3D blade.

## Current limitations

The analytical field is a synthetic benchmark, not turbine sensor data or CFD. The domain is a unit cube and time is normalized. The network is supervised only; the frontend is not integrated with the trained model. The procedural blade does not represent engineering CAD. Week 1 does not implement the PINN loss, DeepXDE, inverse problems, sensor parameter discovery, or GPU-specific tuning.

## Roadmap

- **Week 2:** introduce physics-informed residual and initial/boundary constraints.
- **Week 3:** explore inverse parameter estimation and sensor-informed calibration.
- **Week 4:** connect model outputs to the 3D view and refine deployment/optimization.

These are future directions only; no later-week work is included here.
