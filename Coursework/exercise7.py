"""
exercise7.py -- 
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

# region Load and split data
root = Path(__file__).resolve().parent
x, y = fit.load(root / "data.csv")

(xtr, ytr), (xva, yva), (xte, yte) = fit.split(
    x, y, n_train=30, n_val=30
)

# endregion

# region Train and compare optimisers
H = 20
epochs = 20000
settings = {
    "sgd": [0.01, 0.1, 0.3, 1.0],
    "adam": [0.01, 0.001],
}

fig, ax = plt.subplots(figsize=(10, 5))

epoch_values = np.arange(1, epochs + 1)

for optimiser, learning_rates in settings.items():
    for lr in learning_rates:
        net, history = fit.train(
            xtr, ytr,
            hidden=H,
            epochs=epochs,
            lr=lr,
            optimiser=optimiser,
        )

        # Find the first epoch where training MSE < 0.2
        losses = np.array(history["train"])
        below = np.where(losses < 0.2)[0]

        first_epoch = below[0] + 1 if len(below) else "Never"

        train_mse = fit.mse(net, xtr, ytr)
        val_mse = fit.mse(net, xva, yva)

        print(f"{optimiser.upper()} (lr={lr:g}):")
        print(f"  First epoch below 0.2: {first_epoch}")
        print(f"  Training MSE: {train_mse:.4f}")
        print(f"  Validation MSE: {val_mse:.4f}")

        ax.plot(
            epoch_values,
            history["train"],
            linestyle="--" if optimiser == "adam" else "-",
            label=f"{optimiser.upper()} (lr={lr:g})"
        )

# endregion

# region Format and export the loss figure
ax.set_xscale("log")
ax.set_yscale("log")
ax.set_xlabel("Epoch")
ax.set_ylabel("Training MSE")
ax.set_title("SGD vs Adam Training Loss (H=20)")
ax.axhline(
    y=0.2,
    color="black",
    linestyle=":",
    linewidth=1.5,
    label="MSE = 0.2 threshold"
)
ax.legend(
    loc="upper left",
    bbox_to_anchor=(1.02, 1),
    borderaxespad=0,
    fontsize=10
)
ax.grid(True, which="both", alpha=0.3)

fig.tight_layout()

figure_path = root / "report" / "figures" / "q7.pdf"
figure_path.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(figure_path, bbox_inches="tight")
plt.show()
# endregion
