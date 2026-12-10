"""Observation-only forecasts and tests. Inputs are calibrated differences."""
from fractions import Fraction


def forecast(D):
    half = Fraction(D, 2)
    # Relative correction D predicts the third register and the net excess heat.
    return {'F': (0, D), 'S': (half, 0), 'D': (0, -half)}


def infer(D, R, L):
    predictions = forecast(D)
    if R is None and L is None:
        return '', '', ''
    relative, heat, both = '', '', ''
    for law, (r, h) in predictions.items():
        ok_r = R is None or abs(R-r) <= 12
        ok_h = L is None or abs(L-h) <= {'F': 18, 'S': 6, 'D': 12}[law]
        if R is not None and ok_r:
            relative += law
        if L is not None and ok_h:
            heat += law
        if ok_r and ok_h:
            both += law
    return relative, heat, both
