import Std
namespace Global

-- The independent set covers at most d³ designations per chosen center.
theorem cover (R d n : Nat)
    (counts : List Nat) (h : counts.length = n)
    (b : ∀ c ∈ counts, c ≤ d*d*d)
    (total : R ≤ counts.sum) : R ≤ n * (d*d*d) := by
  apply Nat.le_trans total
  rw [← h]
  clear total h
  induction counts with
  | nil => simp
  | cons c t ih =>
    have p := ih (fun x h => b x (by simp [h]))
    have q := b c (by simp)
    simp only [List.length_cons,List.sum_cons,Nat.add_mul,Nat.one_mul]
    omega

-- Good patches retain the product estimate.
theorem countGood (n bad a t : Nat)
    (p : 2*t*bad ≤ a) (q : a ≤ t*n) (h : t > 0) :
    n ≤ 2*(n-bad) := by
  have w : t*(2*bad) ≤ t*n := by
    rw [← Nat.mul_assoc,Nat.mul_comm t 2];exact Nat.le_trans p q
  have := Nat.le_of_mul_le_mul_left w h
  omega

-- Aligned block of length b inside a future interval of length ≥2b
theorem block (n k b : Nat) (pos : b > 0) (long : k ≥ 2*b) :
    n ≤ (n/b+1)*b ∧ (n/b+1)*b+b ≤ n+k := by
  have r := Nat.mod_add_div n b
  have l := Nat.mod_lt n pos
  rw [Nat.add_mul,Nat.mul_comm (n/b) b,Nat.one_mul]
  omega

-- Expansion of the normalized multiplicative cost in ordered marked times
def part (q : Nat) : List Nat → Nat
  | [] => 1
  | x::xs => (1+q*x)*part q xs

theorem append (q x : Nat) (t : List Nat) :
    part q (x::t) = part q t + q*x*(part q t) := by
  simp [part, Nat.add_mul]

-- geometric iteration on integer ticks when Bz ≤ 1/20
theorem iteration (base term tail : Nat)
    (small : 20*term ≤ tail) (h : 19*tail ≤ 20*base) :
    19*(base+term) ≤ 20*base := by omega

-- Stationary charge norm with elastic peak and zero transfer remainder
theorem excess (z v n : Nat) (p : v ≤ z) :
    n*z = n*v + n*(z-v) := by
  rw [← Nat.mul_add]
  congr 1
  omega

#print axioms cover
#print axioms countGood
#print axioms block
#print axioms append
#print axioms iteration
#print axioms excess
end Global

namespace Global
-- One available representative for every distinct forward column.
theorem cost (R missed overlap selected : Nat) (x : R ≤ missed+selected+1)
    (y : missed ≤ overlap) : 80*R ≤ 80*selected+80+80*overlap := by omega

theorem samples (count norm signal weight : Nat)
    (ms : weight ≤ count*norm+norm)
    (upper : norm*signal ≤ 7) : weight*signal ≤ 7*(count+1) := by
  have c := Nat.mul_le_mul_right signal ms
  have w := Nat.mul_le_mul_left count upper
  rw [Nat.add_mul,Nat.mul_assoc] at c
  omega
#print axioms cost
#print axioms samples
end Global
