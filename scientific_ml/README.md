# AeroTwin Scientific ML

Week 1 is a data-trained PyTorch MLP baseline fitted to reproducible synthetic samples from an analytical heat solution. Despite the retained `TemperaturePINN` class name, it does not use a physics-informed loss.

From this directory, install `python -m pip install -r requirements.txt`, then run `python train.py`, `python evaluate.py`, and `python visualize.py`. Training writes the checkpoint, JSON history, and loss plot under `outputs/`; evaluation writes metrics and a comparison plot. Prediction example: `python predict.py 0.5 0.5 0.5 0.2`.

See [the mathematical model](../docs/week1_mathematical_model.md) for derivation, assumptions, and limitations. Generated values are synthetic analytical targets and are not turbine sensor measurements.
