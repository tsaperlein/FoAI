
"""
Exercise 2 -- Compare training and validation MSE for seeds 0 and 1.
"""
from pathlib import Path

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
(xtr, ytr), (xva, yva), (xte, yte) = fit.split(x, y, n_train=30, n_val=30)

# endregion

# region Phase 1 — Train and compare both seeds

sizes = [0, 1, 2, 3, 5, 10, 20, 50, 100]
plot_sizes = [0.5 if H == 0 else H for H in sizes]

fig, ax = plt.subplots(figsize=(10, 5))

for seed in [0, 1]:
    train_losses = []
    val_losses = []

    for H in sizes:
        net, _ = fit.train(xtr, ytr, hidden=H, epochs=20000, seed=seed)

        train_losses.append(fit.mse(net, xtr, ytr))
        val_losses.append(fit.mse(net, xva, yva))

    style = ":" if seed == 0 else "-"

    ax.plot(plot_sizes, train_losses, "o", linestyle=style,
            color="tab:blue", label=f"Training MSE (seed={seed})")
    ax.plot(plot_sizes, val_losses, "s", linestyle=style,
            color="tab:orange", label=f"Validation MSE (seed={seed})")

# endregion

# region Phase 2 — Format and save the graph

ax.set_xscale("log")
ax.set_xticks(plot_sizes, [str(H) for H in sizes])
ax.set(
    xlabel="Hidden neurons (H)",
    ylabel="Mean Squared Error (MSE)",
    title="Training and Validation MSE vs Network Capacity"
)
ax.legend()
ax.grid(True, alpha=0.3)

fig.tight_layout()

figure_path = root / "report" / "figures" / "q2.pdf"
figure_path.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(figure_path, bbox_inches="tight")

plt.show()

# endregion
