import Std

-- All quantities are integer ticks with unit 10000*d. The necessary
-- inequality uses only three half spaces. No rounding is assumed.
theorem jointNecessary (d X Y U V p r : Int)
    (h1 : U ≤ 10100 * d) (h2 : 99 * U ≤ 100 * V)
    (h3 : 100 * Y ≤ 101 * X)
    (hp : p = U - 4 * X + 30000 * d)
    (hr : r = V - 4 * Y + 30000 * d) :
    101 * p - 100 * r ≤ 50200 * d := by
  omega

-- Use U=10100*d and V=9999*d and construct the low values in quarter ticks.
theorem jointSufficient (d p r X4 Y4 : Int)
    (hp : 0 ≤ p) (hp' : p ≤ 500 * d)
    (hr : 0 ≤ r) (hr' : r ≤ 300 * d)
    (h : 101 * p - 100 * r ≤ 50200 * d)
    (hx : X4 = 40100 * d - p) (hy : Y4 = 39999 * d - r) :
    39600 * d ≤ X4 ∧ X4 ≤ 40400 * d ∧
    39600 * d ≤ Y4 ∧ Y4 ≤ 40400 * d ∧
    99 * X4 ≤ 100 * Y4 ∧ 100 * Y4 ≤ 101 * X4 := by
  omega

#print axioms jointNecessary
#print axioms jointSufficient
