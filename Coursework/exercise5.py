"""
exercise5.py -- 
"""
from pathlib import Path

import fit

# region Load and split data
root = Path(__file__).resolve().parent
x, y = fit.load(root / "data.csv")

(xtr, ytr), (xva, yva), (xte, yte) = fit.split(
    x, y, n_train=30, n_val=30
)

# endregion

# region Train the final model
H = 20
epochs = 20000
lam = 1e-3

net, history = fit.train(
    xtr, ytr,
    hidden=H,
    epochs=epochs,
    weight_decay=lam
)

# endregion

# region Evaluate the final model
train_mse = fit.mse(net, xtr, ytr)
val_mse = fit.mse(net, xva, yva)

# Final test evaluation — once
test_mse = fit.mse(net, xte, yte)

print(f"Training MSE: {train_mse:.3f}")
print(f"Validation MSE: {val_mse:.3f}")
print(f"Test MSE: {test_mse:.3f}")
# endregion
