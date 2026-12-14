-- Core Lean, over coefficients with a faithful integer action.
namespace Fixed0111
structure Space (V : Type) where
  z : V
  u : V
  add : V → V → V
  mul : V → V → V
  k : Int → V → V
  unit_ne : u ≠ z
  zero_mul : ∀ x, mul z x = z
  smzero : ∀ n, k n z = z
  faithful : ∀ n x, n ≠ 0 → k n x = z → x = z
  distrib : ∀ n x y, k n (add x y) = add (k n x) (k n y)
  coeff : ∀ n m x, add (k n x) (k m x) = k (n+m) x
  compose : ∀ n m x, k n (k m x) = k (n*m) x

variable {V : Type} (s : Space V)
-- Q is quadratic in the four transverse coordinates, C = T² S.
theorem euler (Q C T E : V)
    (pot : E = s.add (s.add Q C) (s.k 18 T))
    (ycrit : s.k 2 Q = s.k (-1) C)
    (tcrit : s.k 2 C = s.k (-18) T) :
    s.k 8 E = s.k 108 T := by
  have h : s.k 8 Q = s.k (-4) C := by
    have a := congrArg (s.k 4) ycrit
    rw [s.compose, s.compose] at a
    exact a
  have g : s.k 4 C = s.k (-36) T := by
    have a := congrArg (s.k 2) tcrit
    rw [s.compose, s.compose] at a
    exact a
  rw [pot, s.distrib, s.distrib, h, s.coeff, s.compose]
  change s.add (s.k 4 C) (s.k 144 T) = _
  rw [g, s.coeff]
  rfl

theorem excludes (Q C T S E R : V)
    (pot : E = s.add (s.add Q C) (s.k 18 T))
    (ycrit : s.k 2 Q = s.k (-1) C)
    (tcrit : s.k 2 C = s.k (-18) T)
    (gradient : s.k 2 (s.mul T S) = s.k (-18) s.u)
    (comparison : R = s.k 8 E) : R ≠ s.z := by
  rw [comparison, euler s Q C T E pot ycrit tcrit]
  intro h
  have ht := s.faithful 108 T (by decide) h
  rw [ht, s.zero_mul, s.smzero] at gradient
  exact s.unit_ne (s.faithful (-18) s.u (by decide) gradient.symm)

-- Integer coordinates after a rational projection and common denominator.
theorem solveRows (x y j l r : Int)
    (e1 : -549*x-276*y-148*j+111*l+275*r=0)
    (e2 : -276*x-549*y+148*j-111*l+275*r=0)
    (e3 : -148*x+148*y-96*j+72*l=0) :
    x=y ∧ 3*x=r ∧ 4*j=3*l := by omega

theorem converseRows (x y j l r : Int)
    (h : x=y ∧ 3*x=r ∧ 4*j=3*l) :
    -549*x-276*y-148*j+111*l+275*r=0 ∧
    -276*x-549*y+148*j-111*l+275*r=0 ∧
    -148*x+148*y-96*j+72*l=0 ∧
    111*x-111*y+72*j-54*l=0 := by omega

theorem weighted (p t y h : Int)
    (degree : 12*p = 162*t + 6*y + 3*h)
    (critical : y=0 ∧ h=0) : 8*p=108*t := by omega

theorem affineRank (d k n : Nat)
    (h : d=26 ∧ k+11=d ∧ n+2=k) : k=15 ∧ n=13 ∧ n-4=9 := by omega

#print axioms euler
#print axioms excludes
#print axioms solveRows
#print axioms converseRows
#print axioms weighted
#print axioms affineRank
end Fixed0111
