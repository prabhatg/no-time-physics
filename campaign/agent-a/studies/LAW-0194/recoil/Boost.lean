import Std

namespace Boost
-- Exact finite energy moment. F may be complex. V = ket space.
-- Self-adjointness of H is supplied by moving H to the bra (left).
def moment {F V : Type} [Zero V] [Add V] (sm : F → V → V)
    (x : Nat → F) (density : Nat → V → V) (v : V) : List Nat → V
  | [] => 0
  | i::is => sm (x i) (density i v) + moment sm x density v is

theorem linear {F V : Type} [Zero V] [Add V] (sm : F → V → V)
    (x : Nat → F) (density : Nat → V → V)
    (zero : ∀ a, sm a 0 = 0)
    (add : ∀ a v w, sm a (v+w) = sm a v + sm a w)
    (comm : ∀ a b v, sm a (sm b v) = sm b (sm a v))
    (lin : ∀ i a v, density i (sm a v) = sm a (density i v))
    (v : V) (a : F) (sites : List Nat) :
    moment sm x density (sm a v) sites = sm a (moment sm x density v sites) := by
  induction sites with
  | nil => exact (zero a).symm
  | cons i is ih =>
    simp only [moment, lin, ih, add]
    rw [comm (x i) a]

theorem diagonal {F V : Type} [Mul F] [Sub F] [Zero F]
    (sm : F → V → V) (H K : V → V) (bra : V → F)
    (e ip : F) (v : V)
    (lin : ∀ a u, K (sm a u) = sm a (K u))
    (amp : ∀ a u, bra (sm a u) = a * bra u)
    (right : H v = sm e v)
    (left : ∀ u, bra (H u) = e * bra u)
    (cancel : ∀ a : F, a-a=0) :
    (bra (K (H v)) - bra (H (K v))) - ip = 0 - ip := by
  rw [right, lin, amp, left, cancel]

-- At a fixed momentum, matrix elements of translated densities are constant.
-- Opposite site pairs therefore cancel. This works for each term separately.
theorem centered (L i : Int) : (2*i-(L-1)) + (2*(L-1-i)-(L-1)) = 0 := by
  omega

-- Pointwise boost defect integrated from rest. Integer energy ticks.
theorem split (e r t u p : Int) :
  (e*e-r*r-p*p) - (t*t-u*u-p*p) = (e*e-t*t)-(r*r-u*u) := by omega

-- Schur diagonal self terms cancel even if the two lines have unequal shifts.
theorem exchange (a b j₁ j₂ : Int) :
  (a+b) - ((a-j₁)+(b-j₂)) = j₁+j₂ := by omega

#print axioms linear
#print axioms diagonal
#print axioms centered
#print axioms split
#print axioms exchange
end Boost

namespace Boost
-- Operator resolvent identity used in the cutoff-uniform estimate.
theorem inverse {R : Type} [Add R] [Sub R] [Mul R] [OfNat R 1]
    (mul : ∀ a b c : R, (a*b)*c=a*(b*c))
    (dist : ∀ a b c : R, a*(b-c)=a*b-a*c)
    (one : ∀ a : R, a*1=a)
    (inv : ∀ a b c : R, a+b=c → a=c-b)
    (rearrange : ∀ a b c : R, a-(b-c)=(a-b)+c)
    (r y : R) (hy : y+r*y=1) : y=(1-r)+(r*r)*y := by
  have h := inv _ _ _ hy
  have g : r*y=r-r*(r*y) := by
    calc
      r*y = r*(1-r*y) := congrArg (fun v => r*v) h
      _ = r-r*(r*y) := by rw [dist,one]
  calc
    y = 1-r*y := h
    _ = 1-(r-r*(r*y)) := congrArg (fun v => 1-v) g
    _ = _ := by rw [rearrange, mul]
#print axioms inverse
end Boost
