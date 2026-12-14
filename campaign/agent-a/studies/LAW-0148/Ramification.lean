namespace Law148

-- Coefficient identity after projecting the six block onto (1,1,0,0).
-- The denominator-cleared coordinates have a common integral scale.
theorem rowSum (y₁ y₂ y₃ y₄ tSq : Int)
    (h₁ : -549*y₁ -276*y₂ -148*y₃ +111*y₄ +275*tSq = 0)
    (h₂ : -276*y₁ -549*y₂ +148*y₃ -111*y₄ +275*tSq = 0) :
    3*(y₁ + y₂) = 2*tSq := by omega

-- If valuations of both transverse coordinates are at least 2m
-- then their product cannot match the required order 3m.
theorem cusp (m p q : Int) (e : p + q = 3*m)
    (a : m < p) (b : m < q) :
    (p < 2*m ∧ q < 2*m) := by omega

-- Reduced fifth and sixth coefficients can change with ramification.
-- Once the lower projected coefficient vanishes identically, it gives
-- zero along any family, at every exponent.
theorem projected (A B C : Nat → Int) (m : Nat)
    (G : ∀ i, A i = 0) (tail : C m = 0)
    (identity : A m + B 0 + C m = 0) : B 0 = 0 := by
  rw [G m, tail] at identity
  omega

def contrast (l q c : Int) :=
  3*(l+q) + 3*(l+c) - 2*(3*(q+c))

theorem shift (l q c d : Int) :
  contrast (l+d) (q+d) (c+d) = contrast l q c := by
    unfold contrast
    omega

theorem steps :
   contrast 5 2 2 - contrast 6 4 4 = 6 ∧
   contrast 4 3 3 - contrast 6 4 4 = -6 ∧
   contrast 6 3 3 - contrast 6 4 4 = 6 := by decide

-- Each integer denotes a measurement in units 1/N.
theorem margin (N e dc dl dr : Int)
    (budget : 2*e < 3*N)
    (hc : -e ≤ dc ∧ dc ≤ e)
    (hl : -e ≤ dl ∧ dl ≤ e)
    (hr : -e ≤ dr ∧ dr ≤ e) :
    18*N + dl + dr - 2*dc > 12*N ∧
      6*N + dl + dr - 2*dc < 12*N := by omega

#print axioms rowSum
#print axioms cusp
#print axioms projected
#print axioms shift
#print axioms steps
#print axioms margin
end Law148
