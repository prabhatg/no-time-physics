import Std
namespace Cycle

structure Edge where
  w : Int
  v : Int
  x : Int

def good (d : Int) (e : Edge) := 0 ≤ e.w ∧ e.w*e.v=d

theorem square (a : Int) : 0 ≤ a*a := by
  by_cases h : 0 ≤ a
  · exact Int.mul_nonneg h h
  · have e := Int.mul_nonneg (show 0 ≤ -a by omega) (show 0 ≤ -a by omega)
    rw [Int.neg_mul_neg] at e
    exact e

theorem dual (w v x d t : Int) (a : 0 ≤ w) (b : w*v=d) :
    d*t*x+d*t*x ≤ w*x*x+d*t*t*v := by
  have h := Int.mul_nonneg a (square (x-t*v))
  simp only [Int.sub_mul, Int.mul_sub] at h
  rw [show w*(x*(t*v))=d*t*x by rw [← b]; ac_rfl,
      show w*(t*v*x)=d*t*x by rw [← b]; ac_rfl,
      show w*(t*v*(t*v))=d*t*t*v by rw [← b]; ac_rfl,
      ← Int.mul_assoc w x x] at h
  omega

def cost (es : List Edge) := (es.map fun e => e.w*e.x*e.x).sum
def circ (es : List Edge) := (es.map fun e => e.x).sum
def resist (es : List Edge) := (es.map fun e => e.v).sum

theorem dualSum (es : List Edge) (d t : Int) (h : ∀ e ∈ es, good d e) :
    d*t*circ es+d*t*circ es ≤ cost es+d*t*t*resist es := by
  induction es with
  | nil => simp [cost,circ,resist]
  | cons e es ih =>
    have a := h e (by simp)
    have b := dual _ _ e.x d t a.1 a.2
    have c := ih (fun f q => h f (by simp [q]))
    simp only [cost,circ,resist,List.map_cons,List.sum_cons,Int.mul_add] at c ⊢
    omega

theorem sharpBound (es : List Edge) (d t : Int) (h : ∀ e ∈ es, good d e)
    (optimal : circ es = t * resist es) : d*t*circ es ≤ cost es := by
  have k := dualSum es d t h
  rw [show d*t*t*resist es = d*t*circ es by rw [optimal, Int.mul_assoc (d*t) t _]] at k
  omega

#print axioms square
#print axioms dual
#print axioms dualSum
#print axioms sharpBound
end Cycle
