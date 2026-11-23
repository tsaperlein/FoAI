"""
Exercise 3 -- Track validation loss and compare early stopping.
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

# region Train full and early-stopped models
H = 20
epochs = 20000

net_final, history = fit.train(
    xtr, ytr,
    hidden=H,
    epochs=epochs,
    xval=xva,
    yval=yva
)

best_epoch = int(np.argmin(history["val"])) + 1

# Replay training to the best validation epoch to recover its weights.
net_early, _ = fit.train(
    xtr, ytr,
    hidden=H,
    epochs=best_epoch
)

# endregion

# region Plot the loss history
epoch_values = np.arange(1, epochs + 1)

plt.figure(figsize=(9, 5))
plt.plot(epoch_values, history["train"], label="Training MSE")
plt.plot(epoch_values, history["val"], label="Validation MSE")

plt.xscale("log")
plt.yscale("log")

plt.xlabel("Epoch")
plt.ylabel("Mean Squared Error (MSE)")
plt.title("Training and Validation MSE vs Epoch for H=20")
plt.legend()
plt.grid(True, alpha=0.3)

plt.tight_layout()
figure_dir = root / "report" / "figures"
figure_dir.mkdir(parents=True, exist_ok=True)
plt.savefig(figure_dir / "q3.pdf")

# endregion

# region Plot the fitted curves for Exercise 3(c)
xgrid = np.linspace(-2, 2, 400)

y_final = fit.predict(net_final, xgrid)
y_early = fit.predict(net_early, xgrid)

plt.figure(figsize=(9, 5))

plt.scatter(xtr, ytr, label="Training data", s=20)
plt.plot(xgrid, y_final, label="20,000 epochs")
plt.plot(xgrid, y_early, label=f"Early stopping ({best_epoch} epochs)")

plt.xlabel("Input (x)")
plt.ylabel("Output (y)")
plt.title("Final vs Early-Stopped Model (H=20)")
plt.legend(loc="upper center")
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(figure_dir / "q3c.pdf")
plt.show()
# endregion
