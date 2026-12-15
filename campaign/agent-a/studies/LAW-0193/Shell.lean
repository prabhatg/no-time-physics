import Std
namespace Current
-- Applies to complex columns or, after clearing denominators, Gaussian integers.
-- r is the nonzero real denominator, t the real numerator of the diagonal.
theorem onShell {F V : Type} [Mul F] [Zero F]
    (star : F → F)
    (mul : ∀ x y, star (x*y) = star x * star y)
    (inv : ∀ x, star (star x) = x)
    (zero : star 0 = 0)
    (assoc : ∀ x y z : F, x*y*z=x*(y*z))
    (comm : ∀ x y : F, x*y=y*x)
    (nz : ∀ x y : F, x ≠ 0 → y ≠ 0 → x*y ≠ 0)
    (cancel : ∀ r x y : F, r ≠ 0 → r*x = r*y → x=y)
    (a b : V → F) (p : V) (hp : a p ≠ 0) :
    (∀ i j, a i * star (b j) = b i * star (a j)) ↔
     ∃ r t : F, r ≠ 0 ∧ star r = r ∧ star t = t ∧
       ∀ i, r*b i=t*a i := by
  constructor
  · intro h
    refine ⟨a p * star (a p), a p * star (b p), nz _ _ hp ?_, ?_, ?_, ?_⟩
    · intro e
      have hs := congrArg star e
      rw [inv,zero] at hs
      exact hp hs
    · rw [mul,inv,comm]
    · rw [mul,inv,comm,← h p p]
    · intro i
      rw [assoc,comm (star (a p)),← h i p,comm (a i),← assoc]
  · rintro ⟨r,t,hr,sr,st,e⟩ i j
    have k := congrArg star (e j)
    rw [mul,mul,sr,st] at k
    apply cancel r _ _ hr
    rw [← assoc,comm r (a i),assoc,k,← assoc,comm (a i) t,← assoc r,e]
-- The outer products of a=K e and b=K D e after replacing e e† by P.
theorem compression {T : Type} [Mul T] [Sub T]
    (assoc : ∀ a b c : T, (a*b)*c=a*(b*c))
    (l : ∀ a b c : T, a*(b-c)=a*b-a*c)
    (r : ∀ a b c : T, (a-b)*c=a*c-b*c)
    (K D E H : T) :
    K*((E*H)*D-D*(E*H))*K = (K*E)*(H*D*K)-(K*D*E)*(H*K) := by
  rw [l,r];simp only [assoc]

-- A zero commutator column needs a separate branch.
theorem invisible (b : Int) : 0*b=b*0 := by simp
#print axioms onShell
#print axioms compression
end Current

namespace Disk
-- A shortest connecting chain cannot use a vertex in three different walks.
theorem adjacent (a b c : Nat) (ab : a<b) (bc : b<c)
    (noShortcut : c ≤ a+1) : False := by omega
-- Incidence counting after clearing the weight ratios. Contributions in
-- common units, d is an upper bound of 1/50 on the hit/avoid ratio.
theorem multi (u v w y : Nat)
    (two : 2*v ≤ 5*u) (three : 3*50*w ≤ 4*v)
    (four : 4*50*y ≤ 3*w) : v+w+y ≤ 3*u := by omega

theorem replace (none single many target charge : Nat)
    (old : many ≤ 3*charge) (new : single+3*charge ≤ target) :
    none + single + many ≤ none + target := by omega

theorem radial {X : Type} (p : X → Nat) (f g : X → Nat)
    (cmp : ∀ x, p x * f x ≤ p x * g x) (s : List X) :
    (s.map (fun x => p x * f x)).sum ≤ (s.map (fun x => p x * g x)).sum := by
  induction s with
  | nil => simp
  | cons a l ih => exact Nat.add_le_add (cmp a) ih

-- Weighted chains at any finite truncation under an incoming row bound.
theorem chain (cost : Nat → Nat) (first cap denom step : Nat)
    (pos : 0 < denom) (start : cost 0 ≤ cap)
    (rec : ∀ k, denom*cost (k+1) ≤ first+step*cost k)
    (margin : first+step*cap ≤ denom*cap) (k : Nat) : cost k ≤ cap := by
  induction k with
  | zero => exact start
  | succ k ih =>
    have h := Nat.le_trans (rec k) (Nat.le_trans (Nat.add_le_add_left (Nat.mul_le_mul_left step ih) _) margin)
    apply Nat.le_of_not_lt; intro lt
    have z := Nat.mul_lt_mul_of_pos_left lt pos
    omega

-- A hypothesized positive spectral bin pays at least a linear growth at every lag.
theorem noWeight (C w : Nat) (all : ∀ t : Nat, (t+1)*w ≤ C) : w=0 := by
  by_cases hz : w = 0
  · exact hz
  · have h := Nat.le_trans (Nat.mul_le_mul_left (C+1) (show 1 ≤ w by omega)) (all C)
    omega
#print axioms multi
#print axioms chain
#print axioms noWeight
end Disk
