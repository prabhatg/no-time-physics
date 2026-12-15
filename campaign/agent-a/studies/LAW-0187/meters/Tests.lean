import Std
namespace Meters
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Corrected mean in Gaussian regression after tagging a single constituent
-- intensity above h. Clear g², with c=|Gij|².
theorem regression (g a h c : Int) :
    g*g*a-g*c+c*(g+h)=g*g*a+c*h := by poly

-- Independent tagged flavors conditionally on the gauge field.
theorem pair_excess (r s : Int) :
    (r+s)*(r+s)-r*r=s*(2*r+s) := by poly

-- Common weighting of two reflected records.
theorem cancel (p q w : Int) : w*(p-q)+w*(q-p)=0 := by poly

-- Five-step thermal trace.
theorem thermal (x : Int) :
    (x+x*x*x*x)-(x*x+x*x*x)=x*(1-x)*(1-x*x) := by poly
theorem response (C1 C2 r : Int) (h : C1>C2) (bound : 2*(C1-C2) ≤ r) :
    0<r := by omega

-- Affine count initializer and both tip counts.
theorem counts (t r : Int) :
    (1+t)*(1+t)-r*r-((1-t)*(1-t)-r*r)=4*t := by poly

-- Isolated vertices have identical rows and columns up to permutation.
theorem isolate {α : Type} (R : α → α → Prop) (f : α → α)
    (h : ∀ i, f i = i ∨
      ((∀ j, ¬ R i j ∧ ¬ R j i) ∧ (∀ j, ¬ R (f i) j ∧ ¬ R j (f i))))
    (i j : α) : R i j ↔ R (f i) (f j) := by
  rcases h i with e|⟨a,b⟩
  · rw [e]
    rcases h j with d|⟨a,b⟩
    · rw [d]
    · exact iff_of_false (a i).2 (b i).2
  · exact iff_of_false (a j).1 (b (f j)).1

-- A and B denote (1+t)²−r² and (1+s)²−q². Under radial
-- conformal reparameterization the numerator differs by the dot product.
theorem conformal (u v A B d : Int) :
    (u*u-A)*B*B + (v*v-B)*A*A - 2*d*A*B - (u*B-v*A)*(u*B-v*A)
      = A*B*(2*u*v-A-B-2*d) := by poly
end Meters
