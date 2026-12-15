import Std
namespace Compact

-- A link with arbitrary real and imaginary parts. Includes any compact phase.
def link {R : Type} [Sub R] [Add R] [Mul R] (x y u v c s : R) : R :=
  let r := x-(c*u-s*v)
  let i := y-(s*u+c*v)
  r*r+i*i

section Energy
variable {R : Type} [OfNat R 0] [Add R] [Sub R] [Mul R] [LE R]
variable (square : ∀ x : R, 0 ≤ x*x)
variable (plus : ∀ x y : R, 0 ≤ x → 0 ≤ y → 0 ≤ x+y)
include square plus
theorem linkFloor (x y u v c s : R) :
    0 ≤ link x y u v c s := plus _ _ (square _) (square _)

-- Entries are components after applying the kinetic square root to
-- covariant differences, plus momentum, mass, and Gauss amplitudes.
omit [Sub R] in
theorem positive (amplitudes : List R) (zero : (0:R) ≤ 0) :
    (0:R) ≤ amplitudes.foldr (fun x z => x*x+z) 0 := by
  induction amplitudes with
  | nil => exact zero
  | cons x xs ih => exact plus _ _ (square _) ih
end Energy

-- Two-site truncations, including mass squared one on each site.
-- With theta=4, relative phase pi/2 for linear, pi for Taylor.
def linear (n : Int) := 2*(n*n)+2*(n*n)-8*(n*n)
def taylor (n : Int) := 2*(n*n)+4*(n*n)-16*(n*n)
theorem unbounded (cost target : Int) :
    ∃ n : Int, cost+linear n < target ∧ cost+taylor n < target := by
  let n := cost.natAbs + target.natAbs + 1
  have hc : cost ≤ (cost.natAbs : Int) := Int.le_natAbs
  have ht : -target ≤ ((-target).natAbs : Int) := Int.le_natAbs
  rw [Int.natAbs_neg] at ht
  have hn : 1 ≤ (n:Int) := by omega
  have h := Int.mul_le_mul_of_nonneg_left hn (show 0 ≤ (n:Int) by omega)
  rw [Int.mul_one] at h
  exact ⟨n,by unfold linear taylor; omega⟩

-- Cleared normal and crossed continuity on the canonical wire.
theorem ward (x y : Int) :
    (x-y)*(x+y)=x*x-y*y ∧ (x+y)*(x-y)=x*x-y*y := by
  rw [Int.mul_comm (x+y) (x-y)]
  simp only [Int.sub_mul,Int.mul_add,Int.mul_comm y x]
  omega

-- Lipschitz bound for change of the first zero under freezing.
-- For 0 ≤ E ≤ T suppose derivative of the lowest Schur eigenvalue
-- lies between -3/2 and -1/2 and frozen slope magnitude ≤ 1.
theorem rootError (dist residual frozen : Nat)
    (slope : dist ≤ 2*residual) (fixed : residual ≤ frozen) :
    dist ≤ 2*frozen := by omega

#print axioms positive
#print axioms linkFloor
#print axioms unbounded
#print axioms ward
#print axioms rootError
end Compact
