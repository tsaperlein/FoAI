"""
exercise1.py -- a worked example to get you started.

Fits networks of different sizes to ALL the data and plots the result.
Read it, run it, then copy and adapt it for the later exercises.
"""
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
import fit

plt.rcParams.update({
    "pdf.fonttype": 42,
    "font.size": 12,
    "axes.titlesize": 13,
})

# region Load data
root = Path(__file__).resolve().parent
x, y = fit.load(root / "data.csv")
xgrid = np.linspace(-2, 2, 400)

# endregion

# region Train models and plot fitted curves
sizes = [0, 1, 2, 5, 20, 100]
fig, axes = plt.subplots(2, 3, figsize=(10, 6), sharex=True, sharey=True)
for ax, H in zip(axes.ravel(), sizes):
    net, history = fit.train(x, y, hidden=H, epochs=20000)
    ax.plot(x, y, "o", ms=4)
    ax.plot(xgrid, fit.predict(net, xgrid), "r")
    ax.set_ylim(-2.5, 3)
    ax.set_xticks([-2, -1, 0, 1, 2])
    ax.set_yticks([-2, -1, 0, 1, 2, 3])
    ax.set_title(
        f"H = {H} ({fit.n_params(net)} parameters)\n"
        f"Training MSE = {history['train'][-1]:.3f}"
    )


for ax in axes[-1, :]:
    ax.set_xlabel("x")
for ax in axes[:, 0]:
    ax.set_ylabel("y")
    print(f"H = {H:4d}  parameters = {fit.n_params(net):4d}  "
          f"train MSE = {history['train'][-1]:.3f}")
plt.tight_layout()

figure_path = root / "report" / "figures" / "q1.pdf"
figure_path.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(figure_path)
plt.show()
# endregion
