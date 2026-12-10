"""Week 1 data-trained temperature baseline (not yet a physics-informed model)."""

import torch
from torch import nn


class TemperaturePINN(nn.Module):
    """Four-input MLP baseline; the historical class name is retained for roadmap continuity."""

    def __init__(self) -> None:
        super().__init__()
        self.network = nn.Sequential(
            nn.Linear(4, 64), nn.Tanh(),
            nn.Linear(64, 64), nn.Tanh(),
            nn.Linear(64, 64), nn.Tanh(),
            nn.Linear(64, 64), nn.Tanh(),
            nn.Linear(64, 1),
        )

    def forward(self, inputs: torch.Tensor) -> torch.Tensor:
        if inputs.ndim != 2 or inputs.shape[1] != 4:
            raise ValueError(f"Expected input shape (batch, 4), received {tuple(inputs.shape)}")
        # Keep inference in Kelvin while centering/scaling the learned output.
        return 550.0 + 250.0 * self.network(inputs)
