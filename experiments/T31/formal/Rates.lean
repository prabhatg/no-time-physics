import Lean

namespace CollisionRates
abbrev R := Std.Internal.Rat
-- A positive-band specimen with a,b=12/13,5/13 and c,d=4/5,3/5.
def a : R := 12/13
def b : R := 5/13
def c : R := 4/5
def d : R := 3/5
def h2 : R := 1-(a*c)*(a*c)
def v2 : R := (a*d)*(a*d)/h2
def m2 : R := (b*c)*(b*c)/h2
theorem unit_cosine_pairs : a*a+b*b=1 ∧ c*c+d*d=1 := by decide
theorem moving_specimen : v2=1296/1921 ∧ m2=400/1921 := by decide
theorem proper_factor : 1-v2 = 625/1921 := by decide
theorem mass_response : m2 = c*c*(1-v2) := by decide
theorem two_distinct_rates : m2 < 1-v2 ∧ 1-v2 < 1 := by decide
end CollisionRates
#print axioms CollisionRates.moving_specimen
#print axioms CollisionRates.mass_response
#print axioms CollisionRates.two_distinct_rates
