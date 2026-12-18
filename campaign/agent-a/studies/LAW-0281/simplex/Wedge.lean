import Mathlib.Data.Matrix.Basic
import Mathlib.Tactic.Linarith
namespace Wedge
open Matrix Finset
variable {A : Type} [CommRing A]
abbrev M (A : Type) := Matrix (Fin 4) (Fin 4) A

-- d is any multiplicative character, specialized to the determinant.
variable (d : M A →* A)
-- E contains coframe edge integrals as columns. X is the displacement matrix.
theorem volume (E X Y : M A) (h : Y*X = 1) :
    d (E*Y) * d X = d E := by
  rw [← map_mul, Matrix.mul_assoc, h, mul_one]

-- Each F wedge f wedge f contraction is a finite sum of determinants
-- with two rows from edge covectors and two from f.
variable {I : Type} [Fintype I]
def embedded (w : I → A) (B : I → M A) (X Y : M A) : A :=
  ∑ k, w k * (d (B k * Y) * d X)

theorem action (w : I → A) (B : I → M A) (X Y : M A) (h : Y*X=1) :
    embedded d w B X Y = ∑ k, w k * d (B k) := by
  unfold embedded
  apply sum_congr rfl
  intro k _
  rw [volume d _ _ _ h]

theorem embedding (w : I → A) (B : I → M A)
    (X Y X' Y' : M A) (h : Y*X=1) (h' : Y'*X'=1) :
    embedded d w B X Y = embedded d w B X' Y' := by
  rw [action d _ _ _ _ h, action d _ _ _ _ h']

-- Internal frame rotation acts on the left of a four-column wedge.
theorem rotation (w : I → A) (B R : I → M A) (h : ∀ k, d (R k)=1) :
    (∑ k, w k * d (R k * B k)) = ∑ k, w k * d (B k) := by
  simp only [map_mul, h, one_mul]

-- Link and triangle laws before contraction into the Clifford basis.
theorem triangle (U V W S T Q s t q : M A) (ht : t*T=1) (hq : q*Q=1) :
    (S*U*t)*(T*V*q)*(Q*W*s)=S*(U*V*W)*s := by
  calc
    _ = S*U*(t*T)*V*(q*Q)*W*s := by simp only [Matrix.mul_assoc]
    _ = _ := by simp only [ht,hq,mul_one,Matrix.mul_assoc]

theorem spinor (U G S T s t : M A) (ht : t*T=1) :
    s*G*(S*U*t)*T = (s*G*S)*U := by
  calc
    _ = s*G*S*U*(t*T) := by simp only [Matrix.mul_assoc]
    _ = _ := by rw [ht,mul_one]

-- An orientation reversal of an odd-degree top coefficient leaves no
-- pure-volume partition when the fermion measure is unchanged.
theorem oddZero (Z : ℚ) (h : Z = -Z) : Z = 0 := by linarith
#print axioms volume
#print axioms action
#print axioms embedding
#print axioms rotation
#print axioms triangle
#print axioms spinor
#print axioms oddZero
end Wedge
