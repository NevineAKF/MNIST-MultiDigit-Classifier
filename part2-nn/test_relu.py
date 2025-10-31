from neural_nets import rectified_linear_unit, rectified_linear_unit_derivative

def approx_equal(a, b, eps=1e-9):
    return abs(a - b) <= eps

cases_relu = [
    (-5.0, 0.0),
    (-0.001, 0.0),
    (0.0, 0.0),
    (0.001, 0.001),
    (7.5, 7.5),
]
for x, y_true in cases_relu:
    y_pred = rectified_linear_unit(x)
    assert approx_equal(y_pred, y_true), f"ReLU({x}) = {y_pred}, expected {y_true}"

cases_drelu = [
    (-3.2, 0.0),
    (0.0, 0.0),
    (4.9, 1.0),
]
for x, y_true in cases_drelu:
    y_pred = rectified_linear_unit_derivative(x)
    assert approx_equal(y_pred, y_true), f"ReLU'({x}) = {y_pred}, expected {y_true}"

print("✅ All ReLU tests passed.")
