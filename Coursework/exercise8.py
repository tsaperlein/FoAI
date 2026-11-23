"""
exercise8.py -- Compare central-gap and distributed training-point removal.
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

# region Phase 0 — Load and split data
root = Path(__file__).resolve().parent
x, y = fit.load(root / "data.csv")

(xtr, ytr), (xva, yva), (xte, yte) = fit.split(
    x, y, n_train=30, n_val=30
)
# endregion

# region Phase 1 — Create modified training datasets
# Dataset A: Remove the 6 training points closest to x = 0
remove_a = np.argsort(np.abs(xtr.flatten()))[:6]

xtr_a = np.delete(xtr, remove_a, axis=0)
ytr_a = np.delete(ytr, remove_a, axis=0)


# Dataset B: Remove 6 training points spread across the x range
sorted_indices = np.argsort(xtr.flatten())
remove_b = sorted_indices[2::5]

xtr_b = np.delete(xtr, remove_b, axis=0)
ytr_b = np.delete(ytr, remove_b, axis=0)
# endregion

# region Phase 2 — Train the three models
H = 20
epochs = 20000
weight_decay = 1e-3

# Original model: 30 training observations
net_original, _ = fit.train(
    xtr, ytr,
    hidden=H,
    epochs=epochs,
    weight_decay=weight_decay,
    seed=0
)

# Model A: 24 observations, central gap
net_a, _ = fit.train(
    xtr_a, ytr_a,
    hidden=H,
    epochs=epochs,
    weight_decay=weight_decay,
    seed=0
)

# Model B: 24 observations, spread-out removals
net_b, _ = fit.train(
    xtr_b, ytr_b,
    hidden=H,
    epochs=epochs,
    weight_decay=weight_decay,
    seed=0
)
# endregion

# region Phase 3 — Evaluate training and validation MSE
# Training MSE
train_original = fit.mse(net_original, xtr, ytr)
train_a = fit.mse(net_a, xtr_a, ytr_a)
train_b = fit.mse(net_b, xtr_b, ytr_b)

# Validation MSE (same validation set for all models)
val_original = fit.mse(net_original, xva, yva)
val_a = fit.mse(net_a, xva, yva)
val_b = fit.mse(net_b, xva, yva)

print(f"Original: Train={train_original:.4f}, Val={val_original:.4f}")
print(f"Model A:  Train={train_a:.4f}, Val={val_a:.4f}")
print(f"Model B:  Train={train_b:.4f}, Val={val_b:.4f}")

# Identify the region where training observations were removed
gap_min = np.min(xtr[remove_a])
gap_max = np.max(xtr[remove_a])

# Find validation observations inside that region
gap_mask = (xva.flatten() >= gap_min) & (xva.flatten() <= gap_max)

print(f"\nValidation points inside central gap: {np.sum(gap_mask)}")

if np.sum(gap_mask) >= 3:
    gap_val_a = fit.mse(net_a, xva[gap_mask], yva[gap_mask])
    gap_val_b = fit.mse(net_b, xva[gap_mask], yva[gap_mask])

    print(f"Model A gap validation MSE: {gap_val_a:.4f}")
    print(f"Model B gap validation MSE: {gap_val_b:.4f}")
# endregion

# region Phase 4 — Plot and export the comparison
xgrid = np.linspace(-2, 2, 400)
y_original = fit.predict(net_original, xgrid)

fig, axes = plt.subplots(1, 2, figsize=(11, 4.5), sharex=True, sharey=True)

models = [
    ("A — Central-region removal", net_a, xtr_a, ytr_a, remove_a, val_a),
    ("B — Distributed removal", net_b, xtr_b, ytr_b, remove_b, val_b),
]

for ax, (title, net, xt, yt, removed, val) in zip(axes, models):
    # Highlight the central gap
    ax.axvspan(gap_min, gap_max, color="goldenrod", alpha=0.10)

    # Plot the fitted curves
    ax.plot(xgrid, y_original,
            "--", color="gray", label="30-point baseline")
    ax.plot(xgrid, fit.predict(net, xgrid),
            color="tab:blue", lw=2, label="24-point model")

    # Plot retained and removed observations
    ax.scatter(xt, yt, c="black", s=20, label="Retained training points", zorder=3)
    ax.scatter(xtr[removed], ytr[removed], c="tab:red",
               marker="x", s=45, label="Removed training points", zorder=4)

    ax.set(title=f"{title}\nValidation MSE = {val:.4f}", xlabel="x")
    ax.grid(alpha=0.3)

axes[0].set_ylabel("y")

# Shared legend
fig.legend(*axes[0].get_legend_handles_labels(),
           loc="lower center", bbox_to_anchor=(0.5, 0.01),
           ncol=4, fontsize=10, frameon=False)

fig.tight_layout(rect=(0, 0.12, 1, 1))

# Save figure
figure_path = root / "report" / "figures" / "q8.pdf"
figure_path.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(figure_path, bbox_inches="tight")

plt.show()
# endregion

# region Phase 5 — Final test evaluation
test_a = fit.mse(net_a, xte, yte)

print(f"\nModel A final test MSE: {test_a:.4f}")
print(f"Model A validation MSE: {val_a:.4f}")
# endregion
