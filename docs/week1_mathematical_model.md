# Week 1 mathematical model

## Heat conduction

Heat conduction describes energy transfer through a material in response to temperature gradients. For a homogeneous isotropic solid with constant density ρ, specific heat capacity cp, conductivity k, and internal volumetric generation Q, conservation of energy gives

`ρ cp ∂T/∂t = k (∂²T/∂x² + ∂²T/∂y² + ∂²T/∂z²) + Q`.

Week 1 sets Q=0 and defines thermal diffusivity `α = k/(ρ cp)`, yielding `∂T/∂t = α ∇²T`. The domain is the normalized unit cube `[0,1]³` and normalized time `[0,1]`. Properties are constant and material behavior is homogeneous and isotropic.

## Analytical solution and synthetic data

For zero-source diffusion, a separated spatial eigenfunction `sin(πx) sin(πy) sin(πz)` has Laplacian eigenvalue `−3π²`. Its time factor therefore solves `A'(t)=−3απ²A(t)`, so `A(t)=A(0) exp(−3απ²t)`. Adding a uniform 300 K offset and choosing an initial amplitude of 500 K gives

`T(x,y,z,t)=300 + 500 exp(−3απ²t) sin(πx) sin(πy) sin(πz)`, with α=0.01.

This exact field is sampled at 12,000 seeded, uniformly random float32 points. Each row is `[x,y,z,t]` in `[0,1]⁴`, and its target is one synthetic temperature in Kelvin. The function satisfies the PDE for the excess temperature above the constant 300 K background. It implies zero excess temperature on the cube faces; it is a mathematical demonstration, not turbine sensor data, a turbine geometry solution, or a CFD result.

## Week 1 neural network

The `TemperaturePINN` class contains a fully connected MLP with four inputs, four hidden layers of 64 neurons with `tanh`, and a scalar temperature output. Week 1 fits supervised mean squared error against the analytical samples. The name is retained for the planned project, but this model is not yet physics-informed: no PDE residual or boundary/initial-condition penalty is included in its training objective.

A PINN typically incorporates governing-equation residuals and relevant initial or boundary constraints into its loss, often using automatic differentiation. Those features, inverse parameter estimation, DeepXDE, and GPU-specific optimization are outside Week 1.

## Assumptions and limitations

- Constant properties, no heat generation, isotropy, and a homogeneous material.
- A unit cube rather than blade geometry; normalized time has no seconds conversion.
- The analytic field is chosen for a clean, reproducible baseline, not calibrated physical operating conditions.
- No convection, radiation, contact resistance, phase change, varying material properties, or sensor noise is modeled.
- A fitted MLP can have approximation error and does not inherit PDE compliance merely by learning PDE-generated data.
- The dashboard's blade is a visualization prototype and its timeline is not connected to model predictions.
