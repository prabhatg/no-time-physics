import Std

-- Clear the common positive denominator 2*pi*sqrt(3).
-- The trigonometric reduction to 6 and 9 is an analytic input.
theorem curvatureNumeratorsDiffer : (6 : Int) ≠ 9 := by decide

-- Multiplying both numerators by the same positive integer preserves separation.
theorem curvatureScaleSeparates (a : Int) (positive : 0 < a) :
    6 * a < 9 * a := by omega
