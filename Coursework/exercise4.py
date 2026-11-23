"""
exercise4.py -- 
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

# region Train and select by validation MSE
H = 20
epochs = 20000
lambda_vals = [0, 1e-4, 1e-3, 1e-2, 1e-1]

nets = {}
val_losses = []

# Train networks and record losses
for lam in lambda_vals:
    net, history = fit.train(
        xtr, ytr, hidden=H, epochs=epochs, weight_decay=lam
    )

    nets[lam] = net
    train_mse = fit.mse(net, xtr, ytr)
    val_mse = fit.mse(net, xva, yva)
    val_losses.append(val_mse)

    print(f"λ = {lam:g} | Train MSE = {train_mse:.3f} | Val MSE = {val_mse:.3f}")

# Select best lambda
best_lam = lambda_vals[np.argmin(val_losses)]
print(f"Best λ = {best_lam:g}")

# endregion

# region Plot fitted curves
xgrid = np.linspace(-2, 2, 400)

fig, ax = plt.subplots(figsize=(9, 5))

ax.scatter(xtr, ytr, label="Training data", s=20)

for lam in dict.fromkeys([0, best_lam, 1e-1]):
    ax.plot(
        xgrid,
        fit.predict(nets[lam], xgrid),
        linewidth=2,
        label=f"λ = {lam:g}"
    )

ax.set_xlabel("Input (x)")
ax.set_ylabel("Output (y)")
ax.set_title("Effect of Weight Decay on Fitted Curves (H=20)")
ax.legend()
ax.grid(True, alpha=0.3)

plt.tight_layout()

figure_path = root / "report" / "figures" / "q4.pdf"
figure_path.parent.mkdir(parents=True, exist_ok=True)
plt.savefig(figure_path, bbox_inches="tight")
plt.show()
# endregion
