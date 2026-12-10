"""Train the Week 1 MLP baseline using a reproducible held-out validation split."""

import argparse
import json
import random
from pathlib import Path
from typing import Dict

import matplotlib.pyplot as plt
import numpy as np
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset, random_split

try:
    from .dataset import generate_dataset
    from .models import TemperaturePINN
except ImportError:  # Supports `python train.py` from scientific_ml.
    from dataset import generate_dataset
    from models import TemperaturePINN

DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"


def train_model(epochs: int = 500, output_dir: str = str(DEFAULT_OUTPUT_DIR), seed: int = 42) -> Dict[str, object]:
    """Train and save checkpoint, history, and loss plot; returns actual run summary."""
    if epochs < 1:
        raise ValueError("epochs must be positive")
    random.seed(seed); np.random.seed(seed); torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    x, y = generate_dataset(seed=seed)
    full = TensorDataset(torch.from_numpy(x), torch.from_numpy(y))
    train_count = int(0.8 * len(full))
    val_count = len(full) - train_count
    generator = torch.Generator().manual_seed(seed)
    train_set, val_set = random_split(full, [train_count, val_count], generator=generator)
    train_loader = DataLoader(train_set, batch_size=512, shuffle=True, generator=generator)
    val_loader = DataLoader(val_set, batch_size=512, shuffle=False)
    model = TemperaturePINN().to(device)
    optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
    loss_fn = nn.MSELoss()
    history = {"train_loss": [], "validation_loss": []}
    for epoch in range(epochs):
        model.train(); train_sum = 0.0; train_n = 0
        for batch_x, batch_y in train_loader:
            batch_x, batch_y = batch_x.to(device), batch_y.to(device)
            optimizer.zero_grad(set_to_none=True)
            # Numerically condition the regression target while retaining Kelvin outputs.
            loss = loss_fn((model(batch_x) - 550.0) / 250.0, (batch_y - 550.0) / 250.0)
            if not torch.isfinite(loss):
                raise RuntimeError(f"Non-finite training loss at epoch {epoch + 1}")
            loss.backward(); optimizer.step()
            train_sum += loss.item() * len(batch_x); train_n += len(batch_x)
        model.eval(); val_sum = 0.0; val_n = 0
        with torch.no_grad():
            for batch_x, batch_y in val_loader:
                batch_x, batch_y = batch_x.to(device), batch_y.to(device)
                loss = loss_fn((model(batch_x) - 550.0) / 250.0, (batch_y - 550.0) / 250.0)
                val_sum += loss.item() * len(batch_x); val_n += len(batch_x)
        # Persist and print familiar mean squared error in Kelvin squared.
        train_loss, val_loss = (train_sum / train_n) * 250.0**2, (val_sum / val_n) * 250.0**2
        history["train_loss"].append(train_loss); history["validation_loss"].append(val_loss)
        print(f"Epoch {epoch + 1:03d}/{epochs} | train MSE {train_loss:.6f} | validation MSE {val_loss:.6f}")
    out = Path(output_dir); out.mkdir(parents=True, exist_ok=True)
    checkpoint = out / "temperature_model.pth"
    torch.save({"model_state_dict": model.cpu().state_dict(), "architecture": "TemperaturePINN", "seed": seed}, checkpoint)
    (out / "training_history.json").write_text(json.dumps(history, indent=2), encoding="utf-8")
    fig, ax = plt.subplots(figsize=(8, 5)); ax.plot(history["train_loss"], label="Training")
    ax.plot(history["validation_loss"], label="Validation"); ax.set(xlabel="Epoch", ylabel="MSE (K²)", title="Baseline training history")
    ax.grid(alpha=0.25); ax.legend(); fig.tight_layout(); fig.savefig(out / "loss_curve.png", dpi=180); plt.close(fig)
    return {"device": str(device), "epochs": epochs, "train_samples": train_count, "validation_samples": val_count,
            "final_train_loss": history["train_loss"][-1], "final_validation_loss": history["validation_loss"][-1], "checkpoint": str(checkpoint)}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--epochs", type=int, default=500)
    parser.add_argument("--output-dir", default=str(DEFAULT_OUTPUT_DIR))
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    try:
        print(json.dumps(train_model(args.epochs, args.output_dir, args.seed), indent=2))
    except (ValueError, OSError, RuntimeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
