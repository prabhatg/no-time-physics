import Std.Tactic
-- Increasing the positive band denominator decreases its reciprocal.
-- This cross-product lemma applies to positive integer-scaled bands.
theorem curvatureCrossProduct (hopping band : Int)
    (positive : 0 < hopping) (larger : 4*hopping < band) :
    hopping * (4*hopping) < hopping*band :=
  Int.mul_lt_mul_of_pos_left larger positive
