"""Load a Week 1 checkpoint and predict temperature for one or more [x,y,z,t] points."""

import argparse
from pathlib import Path
from typing import Sequence

import numpy as np
import torch

try:
    from .models import TemperaturePINN
except ImportError:
    from models import TemperaturePINN

DEFAULT_CHECKPOINT = Path(__file__).resolve().parent / "outputs" / "temperature_model.pth"


def predict(coordinates: Sequence[Sequence[float]], checkpoint: str = str(DEFAULT_CHECKPOINT)) -> np.ndarray:
    points = np.asarray(coordinates, dtype=np.float32)
    if points.ndim == 1:
        points = points.reshape(1, -1)
    if points.ndim != 2 or points.shape[1] != 4 or not np.isfinite(points).all() or np.any(points < 0) or np.any(points > 1):
        raise ValueError("provide one or more finite [x, y, z, t] rows, each value in [0, 1]")
    path = Path(checkpoint)
    if not path.is_file():
        raise FileNotFoundError(f"Model checkpoint not found: {path}. Run train.py first.")
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    try:
        saved = torch.load(path, map_location=device, weights_only=True)
    except TypeError:  # PyTorch versions before the weights_only argument.
        saved = torch.load(path, map_location=device)
    model = TemperaturePINN().to(device)
    state = saved.get("model_state_dict", saved)
    model.load_state_dict(state); model.eval()
    with torch.no_grad():
        return model(torch.from_numpy(points).to(device)).cpu().numpy()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("coordinates", nargs="+", type=float, metavar="VALUE", help="four values x y z t")
    parser.add_argument("--checkpoint", default=str(DEFAULT_CHECKPOINT))
    args = parser.parse_args()
    if len(args.coordinates) % 4:
        parser.error("coordinates must contain groups of four values: x y z t")
    rows = np.asarray(args.coordinates, dtype=np.float32).reshape(-1, 4)
    try:
        print(predict(rows, args.checkpoint).reshape(-1).tolist())
    except (ValueError, OSError, RuntimeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
