import Std
namespace Majority
theorem consecutive (z : Int) : 0≤z*(z-1) := by
  by_cases p : 0<z
  · exact Int.mul_nonneg (by omega) (by omega)
  · have h := Int.mul_nonneg (show 0≤ -z by omega) (show 0≤ -(z-1) by omega)
    rwa [Int.neg_mul,Int.mul_neg,Int.neg_neg] at h

theorem lowerHalf (k h a : Int) (lo : k≤h) (hi : h<a) :
    (a-h)*(a+1-h)≤(k-a)*(k-a-1) := by
  have l : (a-h)*(a+1-h) ≤ (a-k)*(a+1-k) :=
    Int.le_trans (Int.mul_le_mul_of_nonneg_right (show a-h≤a-k by omega) (show 0≤a+1-h by omega))
      (Int.mul_le_mul_of_nonneg_left (by omega) (by omega))
  rw [show a-k= -(k-a) by omega,show a+1-k= -(k-a-1) by omega,
    Int.neg_mul,Int.mul_neg,Int.neg_neg] at l
  exact l

def hit (k h : Int) : Int := if k>h then 1 else 0

theorem minor (k h a : Int) (hi : h<a) :
    (a-h)*(a+1-h)-(k-a)*(k-a-1) ≤ (a-h)*(a+1-h)*hit k h := by
  unfold hit
  split
  · rw [Int.mul_one]; have := consecutive (k-a); omega
  · rw [Int.mul_zero]; have := lowerHalf k h a (by omega) hi; omega

theorem cap (k h n : Int) (zero : 0≤k) (top : k≤n) :
    k*(k-h)≤n*(n-h)*hit k h := by
  unfold hit
  split
  · rw [Int.mul_one]
    have a := Int.mul_le_mul_of_nonneg_right top (show 0≤k-h by omega)
    have b := Int.mul_le_mul_of_nonneg_left (show k-h≤n-h by omega) (show 0≤n by omega)
    exact Int.le_trans a b
  · rw [Int.mul_zero]
    have := Int.mul_le_mul_of_nonneg_left (show k-h≤0 by omega) zero
    rwa [Int.mul_zero] at this

theorem aggregate (p q : Int → Int) (h : ∀ i,p i≤q i) (l : List Int) :
    (l.map p).sum≤(l.map q).sum := by
  induction l with
  | nil => simp
  | cons a l ih => simp only [List.map_cons,List.sum_cons]; exact Int.add_le_add (h a) ih

theorem moment (k a : Int) :
    (k-a)*(k-a-1)=k*k-(2*a+1)*k+a*(a+1) := by
  rw [Int.add_mul (2*a),Int.mul_assoc 2,Int.one_mul]
  simp only [Int.add_mul,Int.sub_mul,Int.mul_add,Int.mul_sub,Int.mul_one,Int.one_mul,Int.mul_comm a k]
  omega

theorem witness (k a : Int) (h : k=a ∨ k=a+1) : (k-a)*(k-a-1)=0 := by
  rcases h with h|h
  · rw [h];simp
  · rw [show k-a-1=0 by omega,Int.mul_zero]

theorem cantelliPoint (z gap b : Int) (h : z≤ -gap)
    (g : 0≤gap) (v : 0≤b) :
    (gap+b)*(gap+b)≤(z-b)*(z-b) := by
  have w : gap+b≤ -(z-b) := by omega
  have l := Int.mul_le_mul_of_nonneg_right w (show 0≤gap+b by omega)
  have r := Int.mul_le_mul_of_nonneg_left w (show 0≤ -(z-b) by omega)
  rw [show -(z-b)* -(z-b)=(z-b)*(z-b) by rw [Int.neg_mul,Int.mul_neg,Int.neg_neg]] at r
  exact Int.le_trans l r

theorem positiveScaling (x y w : Int) (xy : y<x) (pos : 0<w) : y*w<x*w :=
  Int.mul_lt_mul_of_pos_right xy pos

theorem tieDecrease (h a b : Nat) (ht : (2*h+2)*b=(2*h+1)*a) (p : 0<a) :
    b<a := by
  apply Nat.lt_of_not_ge
  intro hbad
  have e := Nat.mul_le_mul_left (2*h+2) (show a≤b by omega)
  rw [ht, Nat.add_mul, Nat.add_mul] at e
  omega
end Majority
#print axioms Majority.consecutive
#print axioms Majority.lowerHalf
#print axioms Majority.minor
#print axioms Majority.cap
#print axioms Majority.aggregate
#print axioms Majority.moment
#print axioms Majority.witness
#print axioms Majority.cantelliPoint
#print axioms Majority.positiveScaling
#print axioms Majority.tieDecrease
