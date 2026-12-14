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

theorem adjustment (r d : Int) :
    928*d + 120*r = 0 ↔ 15*r = -116*d := by omega

theorem bare (a b c d : Int) (x : a+c=0) (y : b+d=0) (diff : a ≠ b) :
    c ≠ d := by omega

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

theorem bias (target den : Int) (h : den > 0) :
    ((2*den-3*target)^2 < (den-3*target)^2 ↔ den < 2*target) := by
  have id : (2*den-3*target)^2 - (den-3*target)^2 =
      (3*den)*(den-2*target) := by
    have sub (x y : Int) : x^2-y^2 = (x-y)*(x+y) := by
      simp only [Int.pow_succ, Int.pow_zero, Int.one_mul, Int.sub_mul,
        Int.mul_add, Int.mul_one, Int.mul_sub, Int.add_mul, Int.mul_comm]
      omega
    rw [sub, show 2*den-3*target-(den-3*target)=den by omega,
        show 2*den-3*target+(den-3*target)=3*(den-2*target) by omega,
        ← Int.mul_assoc, Int.mul_comm den 3]
  have hp : 0 < 3*den := by omega
  constructor
  · intro ht
    by_cases c : den < 2*target
    · exact c
    · have hn := Int.mul_nonneg (Int.le_of_lt hp) (show 0 ≤ den-2*target by omega)
      omega
  · intro ht
    have hn := Int.mul_neg_of_pos_of_neg hp (show den-2*target < 0 by omega)
    omega

theorem flat {A E : Type} (V : A → E) (origin : E) (a b : A)
    (za : V a = origin) (zb : V b = origin) (different : a ≠ b) :
    ¬ (∀ x, V x = V a → x = a) := by
  intro unique
  exact different (unique b (zb.trans za.symm)).symm

#print axioms possibleWeights
#print axioms twoInputs
#print axioms transverse
#print axioms adjustment
#print axioms bare
#print axioms noVelocity
#print axioms excludes
#print axioms bias
#print axioms flat
end Joint150
