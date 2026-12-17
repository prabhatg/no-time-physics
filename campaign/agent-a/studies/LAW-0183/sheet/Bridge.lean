import Std
namespace Bridge
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Reversible transfer on scalar probes, translation invariance at negative lag.
theorem reflection {X : Type} (c : Int → X → X → Int)
    (stationary : ∀ t a b, c (-t) a b = c t b a)
    (balance : ∀ t a b, c t a b = c t b a) (t : Int) (a b : X) :
    c (-t) a b = c t a b := (stationary t a b).trans (balance t b a)

-- Exchange 0 and i, reflect 0, then exchange back.
theorem conjugate {X : Type} (q : X → Int) (p r : X → X)
    (s : ∀ x, q (p x) = q x) (f : ∀ x, q (r x) = q x) (x : X) :
    q (p (r (p x))) = q x := by rw [s, f, s]

def form (a b x y z w : Int) :=
  a*(x*x+y*y+z*z+w*w)+b*((x+y+z+w)*(x+y+z+w))
theorem orderRival (x y z w : Int) :
    (x-y)*(x-y)+(x-z)*(x-z)+(x-w)*(x-w)+(y-z)*(y-z)+(y-w)*(y-w)+(z-w)*(z-w)
    = 4*(x*x+y*y+z*z+w*w)-(x+y+z+w)*(x+y+z+w) := by poly

theorem scalarDiagonal (a b : Int)
    (h : form a b 1 1 0 0 = form a b (-1) 1 0 0) : b = 0 := by
  simp [form] at h
  omega

-- Positive polynomials after clearing denominators of F(a)^2-F(b)^2.
theorem monotoneNumerator (a b c d : Int) :
    a*a*(1+2*c*b+d*b*b)-b*b*(1+2*c*a+d*a*a) =
    (a-b)*(a+b+2*c*a*b) := by poly
theorem stackDenominator (x y z : Int) :
    (x+y*z)*(x+y*z) - (x*x-z*z) =
    z*(2*x*y+z*(1+y*y)) := by poly
theorem angular (d t u : Int) :
    d + (3*u*u-2)*t = (d-t)+(3*u*u-1)*t := by poly

-- Finite total contraction cannot erase a positive mismatch in this product bound.
theorem residual (n : Nat) (d f : Nat → Nat)
    (positive : 0 < d 0) (h : ∀ k, d k ≤ f k * d (k+1)) :
    0 < d n := by
  induction n with
  | zero => exact positive
  | succ k ih =>
    have p := h k
    apply Nat.pos_of_ne_zero
    intro hz
    have eq : d (k+1) = 0 := by omega
    rw [eq,Nat.mul_zero] at p
    omega
theorem samePulseImpossible (r : Int)
    (lo : r ≤ 70137+44800) (hi : 284438-44800 ≤ r) : False := by omega

#print axioms scalarDiagonal
#print axioms monotoneNumerator
#print axioms residual
end Bridge
