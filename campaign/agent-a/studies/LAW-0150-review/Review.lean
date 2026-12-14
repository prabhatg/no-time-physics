import Std
namespace Joint150

theorem possibleWeights (w : Nat) (bound : w ≤ 6)
    (phase : (8 - w) % 3 = 1) : w = 1 ∨ w = 4 := by omega

theorem twoInputs (p q residual : Nat) (budget : p+1+(q+1)+residual ≤ 8) :
    p+q+residual ≤ 6 := by omega

-- Ueta, Z, C, B denote N*eta, T*eta^2, chi*T and T^3
-- in one cleared component. No assumption about their independence is needed.
theorem transverse (Ueta Z C B den : Int)
    (normal : 9*Ueta + 2*Z = 0)
    (chi : 9*C - 18*B + Z = 0)
    (row : 2430*den + 54*Ueta - 58*Z + 180*B - 90*C = 0) :
    2*Z = 81*den := by omega

theorem noVelocity {F : Type} [Mul F] [Zero F] (noDiv : ∀ a b : F,
    a ≠ 0 → b ≠ 0 → a*b ≠ 0) (xi : F) (obs : xi*xi=0) : xi=0 := by
  by_cases e : xi=0
  · exact e
  · exact False.elim (noDiv xi xi e e obs)

-- Only characteristic-zero cancellation and neutral elements are used.
structure Data (F : Type) where
  zero : F
  one : F
  mul : F → F → F
  add : F → F → F
  scale : Int → F → F
  nontrivial : one ≠ zero
  kill : ∀ x, mul zero x = zero
  unit : ∀ x, add zero x = x
  scaleZero : ∀ k, scale k zero = zero
  cancel : ∀ k x, k ≠ 0 → scale k x = zero → x = zero

variable {F : Type} (d : Data F)
theorem excludes (t y p8 e : F)
    (row : d.scale 2 (d.mul t (d.mul y y)) = d.scale 81 d.one)
    (euler : d.scale 4 p8 = d.add e (d.scale 54 t))
    (stationary : e = d.zero) (radial : p8 = d.zero) : False := by
  rw [radial, stationary, d.scaleZero, d.unit] at euler
  have t0 := d.cancel 54 t (by decide) euler.symm
  rw [t0, d.kill, d.scaleZero] at row
  exact d.nontrivial (d.cancel 81 d.one (by decide) row.symm)

-- R13 and R14 are the two projected fifth coefficients, with denominators cleared.
-- This abstract implication also works over C. It has no real-order premise.
structure Domain (F : Type) extends Data F where
  nz : ∀ x y, x ≠ zero → y ≠ zero → mul x y ≠ zero
  right : ∀ a, mul a zero = zero

theorem fifth (k : Domain F) (x y xi r13 r14 : F)
    (dx : x ≠ k.zero) (dy : y ≠ k.zero)
    (rows : k.add (k.scale 18 r13) (k.scale 6 r14) =
      k.mul (k.mul (k.mul x x) y) (k.mul xi xi))
    (ok : r13 = k.zero) (ok' : r14 = k.zero) : xi = k.zero := by
  rw [ok, ok', k.scaleZero, k.scaleZero, k.unit] at rows
  by_cases h : xi = k.zero
  · exact h
  · exact False.elim (k.nz _ _ (k.nz _ _ (k.nz _ _ dx dx) dy) (k.nz _ _ h h) rows.symm)

theorem fixedSeparator (k : Domain F) (r x v mv mw W : F)
    (dr : r ≠ k.zero) (dx : x ≠ k.zero) (dv : v ≠ k.zero)
    (eq : k.scale 27 (k.mul v mv) = k.add (k.scale 27 (k.mul W mw))
      (k.scale (-8) (k.mul r (k.mul (k.mul (k.mul x x) (k.mul x x)) (k.mul v (k.mul v v))))))
    (m : mv = k.zero) (n : mw = k.zero) : False := by
  rw [m, n, k.right, k.right, k.scaleZero, k.unit] at eq
  have x2 := k.nz x x dx dx
  exact k.nz _ _ dr (k.nz _ _ (k.nz _ _ x2 x2) (k.nz _ _ dv (k.nz _ _ dv dv)))
    (k.cancel (-8) _ (by decide) eq.symm)

-- Truncation arithmetic for u=t X, t=s^m and projected equations.
theorem sufficient (m n : Nat) (hn : 7*m ≤ n) :
    4*m ≤ n-3*m ∧ 3*m ≤ n-4*m  := by omega

theorem mixedSeventh (t2 eta2 dxi : Int)
    (source : 54*dxi = eta2 - 18*t2) (zeroY : eta2 = 0) :
    3*dxi = -t2 := by omega
#print axioms possibleWeights
#print axioms twoInputs
#print axioms transverse
#print axioms excludes
#print axioms fifth
#print axioms fixedSeparator
#print axioms sufficient
#print axioms mixedSeventh

-- The common factor is x^2 y^2 v. The output is multiplied by nine.
theorem sixth (k : Domain F) (x y v r eta : F)
    (dx : x ≠ k.zero) (dy : y ≠ k.zero) (dv : v ≠ k.zero) (dr : r ≠ k.zero)
    (rRow : k.mul eta (k.mul (k.mul (k.mul x x) (k.mul y y)) v) = k.zero) :
    eta = k.zero ∧ k.mul r (k.mul (k.mul (k.mul x x) (k.mul y y)) v) ≠ k.zero := by
  have g := k.nz _ _ (k.nz _ _ (k.nz _ _ dx dx) (k.nz _ _ dy dy)) dv
  refine ⟨?_,k.nz _ _ dr g⟩
  by_cases e : eta = k.zero
  · exact e
  · exact False.elim (k.nz _ _ e g rRow)

-- Integrating the radial polynomial: there are six bundle inputs.
theorem divisor (a b c : Int) (radial : a = 6*b) (same : a = 6*c) :
    b = c := by omega

#print axioms sixth
#print axioms divisor
end Joint150
