import Std
namespace Arrival
-- Scaled nonnegative integer probabilities. Each success row is bounded
-- by u from Bessel's inequality applied to orthogonal incoming states.
def total : List Int → Int
| [] => 0
| v :: vs => v + total vs
theorem rows (vs : List Int) (u : Int) (h : ∀ v ∈ vs, v ≤ u) :
    total vs ≤ (vs.length : Int) * u := by
  induction vs with
  | nil => simp [total]
  | cons a t ih =>
    have x := h a (by simp)
    have y := ih (by intro b hb; exact h b (by simp [hb]))
    simp only [total, List.length_cons, Int.natCast_add, Int.natCast_one, Int.add_mul, Int.one_mul]
    omega
theorem capacity (vs : List Int) (u k : Int)
    (bound : ∀ v ∈ vs, v ≤ u)
    (hit : 9 * (k*u) ≤ 10 * total vs) :
    9 * (k*u) ≤ 10 * ((vs.length : Int)*u) := by
  have a := rows vs u bound
  omega
theorem sixteen (d : Int) (h : 9*16 ≤ 10*d) : d ≥ 15 := by omega
theorem overlap (s f unit : Int) (orth : 9*s+f=0)
    (bounded : -unit ≤ f ∧ f ≤ unit) :
    -unit ≤ 9*s ∧ 9*s ≤ unit := by omega
theorem commonRecord (s f unit : Int) (pos : 0 < unit) (same : s=unit)
    (orth : 9*s+f=0) (bounded : -unit ≤ f ∧ f ≤ unit) : False := by omega
theorem superpose (base v hi lo : Int)
    (p : hi=base+v) (q : lo=base-v)
    (b : 9*v ≤ base) : 9*(hi-lo) ≤ hi+lo := by omega
theorem release (p q : Int) (a : p=90) (b : q=80) :
    p*q=7200 ∧ (100-p)*(100-p)=100 ∧ p*(100-q)+(100-p)*p=2700 := by
  rw [a,b]
  decide
theorem center (s r m h pair : Int)
    (a : s=m+h) (b : pair=r+m) : s+r=h+pair := by omega
theorem ledger (n hold decay pair : Int) (norm : n+hold+decay+pair=100) :
    16*n+(8+3+5)*hold+(8+3+5)*decay+(3+11+1+1)*pair=1600 := by omega
theorem charges (n hold decay pair : Int) (norm : n+hold+decay+pair=100) :
    (2*n+hold+decay+2*pair)+(hold+decay)=200 := by omega
theorem split (a b y eps : Int) (pa : y-a ≤ eps) (pb : b-y ≤ eps) :
    b-a ≤ 2*eps := by omega
theorem rival (a b y : Int) (pa : a ≤ -164237) (pb : b ≥ 164240) :
    y-a ≥ 164238 ∨ b-y ≥ 164238 := by omega
-- K relative frequency, A and B offset shares of total frequency W.
theorem interval (A B K : Int) (x : 0 ≤ 3+A-K) (y : 0 ≤ 13+B+K) :
    -13-B ≤ K ∧ K ≤ 3+A := by omega
theorem width (A B W : Int) (w : A+B=W) :
    (3+A)-(-13-B)=16+W := by omega
end Arrival
namespace Arrival
-- Bound the quadratic form of the two link pairs given Cauchy bounds
-- on each directed overlap, in a common fixed-point denominator.
theorem band (n x y : Int) (p : -n ≤ x ∧ x ≤ n)
    (q : -n ≤ y ∧ y ≤ n) :
    14*n ≤ 16*n-x-y ∧ 16*n-x-y ≤ 18*n := by omega
theorem allowedOutgoing (a b : Int) (x : -1 ≤ a ∧ a ≤ 1)
    (y : -1 ≤ b ∧ b ≤ 1) : 2 ≤ 3+a ∧ 10 ≤ 13+b-2 := by omega
end Arrival
