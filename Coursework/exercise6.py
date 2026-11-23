"""Exercise 6 -- Estimate generalisation error on fresh data."""
from pathlib import Path

import numpy as np
import make_data
import fit

# region Generate fresh data and split the original dataset
rng = np.random.default_rng(123)
xbig, ybig = make_data.make(10000, rng)

root = Path(__file__).resolve().parent
x, y = fit.load(root / "data.csv")

(xtr, ytr), (xva, yva), (xte, yte) = fit.split(
    x, y, n_train=30, n_val=30
)
# endregion

# region Estimate regularised model and true function errors
H = 20
epochs = 20000

net_regularised, _ = fit.train(
    xtr, ytr,
    hidden=H,
    epochs=epochs,
    weight_decay=1e-3
)

true_error_estimate = fit.mse(net_regularised, xbig, ybig)
print(f"Estimated true error: {true_error_estimate:.4f}")

mean = np.mean((make_data.true_function(xbig) - ybig)**2)
print(f"Mean squared error of the true function: {mean:.4f}")
# endregion

# region Compare unregularised model errors for Exercise 6(c)
net_unregularised, _ = fit.train(
    xtr, ytr,
    hidden=H,
    epochs=epochs,
    weight_decay=0,
)

fresh_mse = fit.mse(net_unregularised, xbig, ybig)
val_mse = fit.mse(net_unregularised, xva, yva)
test_mse = fit.mse(net_unregularised, xte, yte)

print(f"Fresh-data MSE: {fresh_mse:.4f}")
print(f"Validation MSE: {val_mse:.4f}")
print(f"Test MSE: {test_mse:.4f}")
print(f"Validation difference: {abs(val_mse - fresh_mse):.4f}")
print(f"Test difference: {abs(test_mse - fresh_mse):.4f}")
# endregion
