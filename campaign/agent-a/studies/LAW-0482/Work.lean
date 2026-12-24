import Mathlib

namespace L482

-- d is bounded above by the one-quantum multiplicity via lowering.
theorem capacity (d : ℕ → ℕ) (h : ∀ n, d (n+1) ≤ d n)
    (h0 : d 0 = 1) (n : ℕ) : d n ≤ 1 := by
  induction n with
  | zero => exact h0.le
  | succ n ih => exact le_trans (h n) ih

-- Real and imaginary coordinates of two vectors in one complex line.
theorem rankOne (x y u v : ℝ) :
    (x*x+y*y)*(u*u+v*v)=(x*u+y*v)^2+(x*v-y*u)^2 := by ring

theorem impossible (k x y u v : ℝ) (hk : 1 < k)
    (a : x*x+y*y = 2*(k-1)) (b : u*u+v*v=k)
    (c : x*u+y*v=k-1) (d : x*v-y*u=0) : False := by
  have h := rankOne x y u v
  rw [a,b,c,d] at h
  nlinarith [mul_pos (sub_pos.mpr hk) (show 0 < k+1 by linarith)]

theorem overlap (k : ℝ) (hk : 1 < k) :
    2*(k-1)^2 < (2*(k-1))*k := by nlinarith

theorem robust (a b c e : ℝ) (he : 0 ≤ e) (ht : e < 7/50)
    (ha : 1-e ≤ a) (hb : 1-e ≤ b) (hc : 0 ≤ c)
    (hu : c ≤ 71/100+e) : c^2 < a*b := by
  have ha' : c < a := by linarith
  have hb' : c < b := by linarith
  nlinarith [mul_pos (sub_pos.mpr ha') (sub_pos.mpr hb'),
    mul_nonneg hc (sub_pos.mpr ha').le, mul_nonneg hc (sub_pos.mpr hb').le]

def X (r : ℂ × ℂ) : ℂ × ℂ := (r.2, r.1)
def Z (r : ℂ × ℂ) : ℂ × ℂ := (r.1, -r.2)
def H (t : ℂ) (r : ℂ × ℂ) : ℂ × ℂ :=
  (t*(r.1+r.2),t*(r.1-r.2))

theorem swapWord (t : ℂ) (ht : 2*t^2=1) (r : ℂ × ℂ) :
    H t (Z (H t r)) = X r := by
  apply Prod.ext
  · simp only [H,Z,X]
    linear_combination r.2 * ht
  · simp only [H,Z,X]
    linear_combination r.1 * ht

theorem turnWord (r : ℂ × ℂ) : X (Z (X (Z r))) = -r := by
  ext <;> simp [X,Z]

-- h is the phase induced by H on the saturated two-mode line.
theorem localLine (h : ℂ) (hh : h*h=1) : h*(-1)*h = -1 := by
  linear_combination -hh

theorem equalWords (r : ℂ × ℂ) (h : ℂ) (hh : h*h=1) :
    X (Z (X (Z r))) = (h*(-1)*h) • r := by
  rw [turnWord, localLine h hh]
  simp

theorem clusterParity (n : ℕ) : (-1:ℤ)^(n*n) = (-1:ℤ)^n := by
  rcases Nat.even_or_odd n with ⟨k,h⟩ | ⟨k,h⟩
  · rw [pow_mul, h, pow_add, ← mul_pow]
    norm_num
  · rw [pow_mul]
    have hn : (-1:ℤ)^n = -1 := by
      rw [h, pow_add, pow_mul]
      norm_num
    rw [hn]
    exact hn

theorem moveParity (a b : ℕ) :
    (-1:ℤ)^(a+b) = (-1:ℤ)^a * (-1:ℤ)^b := pow_add _ _ _

theorem repeatExchange (x : ℂ) (h : x*x=1) : x=1 ∨ x= -1 := by
  have hh : (x-1)*(x+1) = 0 := by linear_combination h
  rcases mul_eq_zero.mp hh with h1|h1
  · exact Or.inl (sub_eq_zero.mp h1)
  · exact Or.inr (eq_neg_of_add_eq_zero_left h1)

theorem noDim (allowed : ℕ → Prop) (h : allowed 2) :
    ¬ (∀ d, allowed d ↔ 3 ≤ d) := by
  intro hall
  have := (hall 2).mp h
  omega

theorem centralLoop (t : ℂ) (ht : t = -1) : t*t = 1 := by rw [ht]; norm_num

theorem phaseCancel (u v : ℂ) (hu : u ≠ 0) (hv : v ≠ 0) :
    u*v*u⁻¹*v⁻¹=1 := by field_simp

theorem rival (n : ℝ) (h : n=1) : 1-2*n= -1 := by linarith

theorem singlet (s : ℤ) : s*(-1)*(-1)=s := by ring

theorem determinant (a b c d : ℂ) : c*b-d*a = -(a*d-b*c) := by ring
end L482

#print axioms L482.capacity
#print axioms L482.rankOne
#print axioms L482.impossible
#print axioms L482.overlap
#print axioms L482.robust
#print axioms L482.swapWord
#print axioms L482.turnWord
#print axioms L482.localLine
#print axioms L482.equalWords
#print axioms L482.clusterParity
#print axioms L482.moveParity
#print axioms L482.repeatExchange
#print axioms L482.noDim
#print axioms L482.centralLoop
#print axioms L482.phaseCancel
#print axioms L482.rival
#print axioms L482.singlet
#print axioms L482.determinant

namespace L482

-- An occupation ceiling at k supplies a line for the two descendant paths.
-- No spatial group is used. The representation-theory step giving the
-- scalar identities is derived in model.md.
theorem onlyOne (k : ℕ) (hk : 1 ≤ k)
    (paths : 1 < k → ∃ x y u v : ℝ,
      x*x+y*y=2*((k:ℝ)-1) ∧ u*u+v*v=(k:ℝ) ∧
      x*u+y*v=(k:ℝ)-1 ∧ x*v-y*u=0) : k = 1 := by
  by_contra h
  have h2 : 1 < k := by omega
  obtain ⟨x,y,u,v,a,b,c,d⟩ := paths h2
  exact impossible k x y u v (by exact_mod_cast h2) a b c d

theorem turnAndExchange (n : ℕ) (r : ℂ × ℂ) (h : ℂ) (hh : h*h=1) :
    X (Z (X (Z r))) = (h*(-1)*h) • r ∧
    (-1:ℤ)^(n*n) = (-1:ℤ)^n := ⟨equalWords r h hh, clusterParity n⟩

end L482
#print axioms L482.onlyOne
#print axioms L482.turnAndExchange
