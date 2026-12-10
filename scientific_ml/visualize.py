"""Visualize the analytical Week 1 heat field and time evolution."""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"

try:
    from .dataset import analytical_temperature
except ImportError:
    from dataset import analytical_temperature


def create_visualizations(output_dir: str = str(DEFAULT_OUTPUT_DIR), z: float = 0.5, time: float = 0.0) -> None:
    if not 0 <= z <= 1 or not 0 <= time <= 1:
        raise ValueError("z and time must be in [0, 1]")
    out = Path(output_dir); out.mkdir(parents=True, exist_ok=True)
    axis = np.linspace(0, 1, 160, dtype=np.float32)
    xx, yy = np.meshgrid(axis, axis)
    coords = np.column_stack((xx.ravel(), yy.ravel(), np.full(xx.size, z), np.full(xx.size, time)))
    field = analytical_temperature(coords).reshape(xx.shape)
    fig, ax = plt.subplots(figsize=(8, 6)); image = ax.imshow(field, origin="lower", extent=(0, 1, 0, 1), cmap="inferno", aspect="equal")
    ax.set(xlabel="x (normalized)", ylabel="y (normalized)", title=f"Analytical temperature at z={z:.2f}, t={time:.2f}")
    fig.colorbar(image, ax=ax, label="Temperature (K)"); fig.tight_layout(); fig.savefig(out / "temperature_heatmap.png", dpi=240); plt.close(fig)
    times = np.linspace(0, 1, 160, dtype=np.float32)
    locations = [(0.5, 0.5, 0.5), (0.25, 0.5, 0.5), (0.75, 0.5, 0.5)]
    fig, ax = plt.subplots(figsize=(8, 5))
    for x, y, zc in locations:
        points = np.column_stack((np.full_like(times, x), np.full_like(times, y), np.full_like(times, zc), times))
        ax.plot(times, analytical_temperature(points), label=f"({x:.2f}, {y:.2f}, {zc:.2f})")
    ax.set(xlabel="Normalized time", ylabel="Temperature (K)", title="Analytical temperature evolution"); ax.grid(alpha=.25); ax.legend(title="(x, y, z)")
    fig.tight_layout(); fig.savefig(out / "temperature_evolution.png", dpi=220); plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__); parser.add_argument("--output-dir", default=str(DEFAULT_OUTPUT_DIR))
    parser.add_argument("--z", type=float, default=.5); parser.add_argument("--time", type=float, default=0.0); args = parser.parse_args()
    create_visualizations(args.output_dir, args.z, args.time)


if __name__ == "__main__": main()
