"""Evaluate an actual checkpoint on the deterministic held-out 20% split."""

import argparse
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import torch
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

try:
    from .dataset import generate_dataset
    from .models import TemperaturePINN
except ImportError:
    from dataset import generate_dataset
    from models import TemperaturePINN

DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"


def evaluate(checkpoint: str = str(DEFAULT_OUTPUT_DIR / "temperature_model.pth"), output_dir: str = str(DEFAULT_OUTPUT_DIR), seed: int = 42):
    x, y = generate_dataset(seed=seed)
    generator = torch.Generator().manual_seed(seed)
    train_count = int(0.8 * len(x))
    indices = torch.randperm(len(x), generator=generator).numpy()[train_count:]
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    path = Path(checkpoint)
    if not path.is_file():
        raise FileNotFoundError(f"Model checkpoint not found: {path}. Run train.py first.")
    try:
        saved = torch.load(path, map_location=device, weights_only=True)
    except TypeError:
        saved = torch.load(path, map_location=device)
    model = TemperaturePINN().to(device); model.load_state_dict(saved.get("model_state_dict", saved)); model.eval()
    with torch.no_grad():
        prediction = model(torch.from_numpy(x[indices]).to(device)).cpu().numpy().reshape(-1)
    actual = y[indices].reshape(-1)
    metrics = {"sample_count": int(len(indices)), "mse_K2": float(mean_squared_error(actual, prediction)),
               "rmse_K": float(np.sqrt(mean_squared_error(actual, prediction))),
               "mae_K": float(mean_absolute_error(actual, prediction)), "r2": float(r2_score(actual, prediction))}
    out = Path(output_dir); out.mkdir(parents=True, exist_ok=True)
    (out / "evaluation_metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    error = prediction - actual
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
    axes[0].scatter(actual, prediction, s=8, alpha=.45); axes[0].set(xlabel="Analytical (K)", ylabel="Predicted (K)", title="Prediction vs analytical")
    axes[1].scatter(np.arange(len(actual)), actual, s=8, alpha=.6); axes[1].set(xlabel="Held-out sample", ylabel="Temperature (K)", title="Analytical temperature")
    axes[2].scatter(np.arange(len(error)), error, s=8, alpha=.6, c=np.abs(error), cmap="magma"); axes[2].set(xlabel="Held-out sample", ylabel="Prediction − analytical (K)", title="Prediction error")
    for ax in axes: ax.grid(alpha=.2)
    fig.tight_layout(); fig.savefig(out / "evaluation_comparison.png", dpi=180); plt.close(fig)
    return metrics


def main():
    parser = argparse.ArgumentParser(description=__doc__); parser.add_argument("--checkpoint", default=str(DEFAULT_OUTPUT_DIR / "temperature_model.pth"))
    parser.add_argument("--output-dir", default=str(DEFAULT_OUTPUT_DIR)); parser.add_argument("--seed", type=int, default=42); args = parser.parse_args()
    try: print(json.dumps(evaluate(args.checkpoint, args.output_dir, args.seed), indent=2))
    except (ValueError, OSError, RuntimeError) as exc: parser.error(str(exc))


if __name__ == "__main__": main()
