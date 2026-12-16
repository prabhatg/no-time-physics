import Std
namespace Local

-- Unnormalized two-port transformations. Sum/difference on each real component.
theorem split (x y : Int) :
    (x+y)*(x+y)+(x-y)*(x-y)=2*(x*x+y*y) := by
  simp only [Int.add_mul,Int.sub_mul,Int.mul_sub,Int.mul_add,Int.mul_comm y x]
  omega

theorem tap (x y : Int) :
    (3*x-4*y)*(3*x-4*y)+(4*x+3*y)*(4*x+3*y)=25*(x*x+y*y) := by
  have h3 : ∀ n : Int, 3*n=n+n+n := by intro n; omega
  have h4 : ∀ n : Int, 4*n=n+n+n+n := by intro n; omega
  simp only [h3,h4,Int.add_mul,Int.sub_mul,Int.mul_sub,Int.mul_add, Int.mul_comm y x]
  omega

-- Global charge and excitation energy in common units.
def totals (a b : Int) := (a-b,a+b)
theorem circuit (a b c d e f : Int) (h1 : a=c+e) (h2 : b=d+f) :
    totals a b = ((totals c d).1+(totals e f).1,
                  (totals c d).2+(totals e f).2) := by
  unfold totals
  simp
  omega

-- Reachability of every nonzero contribution to a causal recurrence.
theorem support {I : Type} (R : I → I → Prop)
    (trans : ∀ i j k, R i j → R j k → R i k)
    (s t : I) (no : ¬ R s t) (p : List I)
    (parent : ∀ i ∈ p, R i t) (co amp : I → Int)
    (source : ∀ i, ¬ R s i → i ≠ s → amp i = 0) :
    (p.map (fun i => co i * amp i)).sum = 0 := by
  induction p with
  | nil => simp
  | cons i p ih =>
    have h := parent i (by simp)
    have j := source i (fun x => no (trans s i t x h)) (by intro a; rw [a] at h; exact no h)
    simp [j,ih (fun k hk => parent k (by simp [hk]))]

-- Cross term in the product of two first- or second-order phase Grams.
-- The coefficients r,s,t can be arbitrary entries in the history Gram factors.
theorem banks {A : Type} [Mul A] [Add A] [OfNat A 0]
    (dist : ∀ a b c : A, a*(b+c)=a*b+a*c)
    (zero : ∀ a : A, a*0=0)
    (m x y z : A) (phase : x+y+z=0) : m*x+m*y+m*z=0 := by
  rw [←dist, ←dist, phase, zero]

#print axioms split
#print axioms tap
#print axioms circuit
#print axioms support
#print axioms banks
end Local

namespace Local
-- One event removes consumed ports, retaining the others. Work in
-- abstract units satisfying the two local number balances.
inductive Active : Nat → Nat → Nat → Prop
| start (n : Nat) : Active n n 0
| arrive {n kept active : Nat}
    (h : Active n active kept)
    (received other bright dark tapped live : Nat)
    (takein : active = received + other)
    (mix : received = bright + dark)
    (tapout : bright = live + tapped) :
    Active n (other+live) (kept+dark+tapped)

theorem anyCut {n active kept : Nat} (h : Active n active kept) :
    active+kept=n := by
  induction h with
  | start => simp
  | arrive h received other bright dark tapped live takein mix tapout ih => omega
#print axioms anyCut
end Local
