import Std
namespace Measure
-- Finite sums after common-denominator scaling. Pair rows include
-- accepted stress cost and current benefit encoded as integers.
def benefit (s : List (Int × Int)) := (s.map Prod.fst).sum
def cost (s : List (Int × Int)) := (s.map Prod.snd).sum
def surplus (s : List (Int × Int)) (r : Int) :=
  (s.map (fun a => max (a.1-r*a.2) 0)).sum

theorem budget (s : List (Int × Int)) (r : Int) :
    benefit s ≤ r * cost s + surplus s r := by
  unfold benefit cost surplus
  induction s with
  | nil => simp
  | cons x l ih =>
    simp only [List.map_cons, List.sum_cons, Int.mul_add]
    omega

theorem rejection (s : List (Int × Int)) (r target limit : Int)
    (hr : 0 ≤ r) (hc : cost s ≤ limit)
    (ex : r * limit + surplus s r < target) : benefit s < target := by
  have h := Int.mul_le_mul_of_nonneg_left hc hr
  have h1 := budget s r
  omega

theorem exchange (a b v w : Int) (h : b ≤ a) (hc : w ≤ v) :
    0 ≤ (a-b)*(v-w) :=
  Int.mul_nonneg (by omega) (by omega)

-- At unequal waves the two inverse readings fix a unique minimal vertex.
theorem wardUnique (q r c d h j x y : Int) (ne : q ≠ r)
    (hx : q*c+h=x) (hy : r*c+h=y)
    (kx : q*d+j=x) (ky : r*d+j=y) : c=d ∧ h=j := by
  have m : (q-r)*(c-d)=0 := by
    rw [Int.sub_mul,Int.mul_sub,Int.mul_sub]
    omega
  have eq : c=d := by
    rcases Int.mul_eq_zero.mp m with a|a
    · omega
    · omega
  subst d
  exact ⟨rfl,by omega⟩

theorem seagull (q c h x : Int) (m : q*c+h=x) (hh : h>0) : q*c<x := by omega
theorem contact (a b u v : Int) (h : a=b) (d : u≠v) : a+u ≠ b+v := by omega

-- Four-volume intensity with a free inverse-volume production law.
theorem density (n m d v : Nat) (eq : n=m*d) : n*v=m*(d*v) := by
  rw [eq,Nat.mul_assoc]
#print axioms budget
#print axioms rejection
#print axioms exchange
#print axioms wardUnique
#print axioms seagull
#print axioms contact
#print axioms density
end Measure
