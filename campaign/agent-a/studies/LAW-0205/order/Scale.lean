import Std
namespace Scales
-- Positive rational scales before quotient by cross multiplication.
structure P where
  n : Nat
  d : Nat
  pn : 0 < n
  pd : 0 < d
def same (a b : P) := a.n*b.d = b.n*a.d
def one : P := ⟨1,1,by decide,by decide⟩
def rev (a : P) : P := ⟨a.d,a.n,a.pd,a.pn⟩
def mul (a b : P) : P :=
  ⟨a.n*b.n,a.d*b.d,Nat.mul_pos a.pn b.pn,Nat.mul_pos a.pd b.pd⟩
def power (a : P) (k : Nat) : P :=
  ⟨a.n^k,a.d^k,Nat.pow_pos a.pn,Nat.pow_pos a.pd⟩
theorem equiv : Equivalence same := by
  constructor
  · intro x; rfl
  · intro x y h; exact Eq.symm h
  · intro a b c ab bc
    unfold same at *
    apply Nat.eq_of_mul_eq_mul_left b.pd
    calc
      _ = a.n*b.d*c.d := by ac_rfl
      _ = b.n*a.d*c.d := by rw [ab]
      _ = b.n*c.d*a.d := by ac_rfl
      _ = c.n*b.d*a.d := by rw [bc]
      _ = _ := by ac_rfl
theorem well {a b c d : P} (h : same a b) (j : same c d) :
    same (mul a c) (mul b d) := by
  simp only [same,mul] at *
  calc
    _ = (a.n*b.d)*(c.n*d.d) := by ac_rfl
    _ = (b.n*a.d)*(d.n*c.d) := by rw [h,j]
    _ = _ := by ac_rfl
theorem invWell {a b : P} (h : same a b) : same (rev a) (rev b) := by
  simp only [same,rev] at *
  rw [Nat.mul_comm,← h,Nat.mul_comm]
theorem laws (a b c : P) :
    same (mul (mul a b) c) (mul a (mul b c)) ∧ same (mul one a) a ∧
    same (mul a (rev a)) one ∧ same (mul a b) (mul b a) := by
  simp only [same,mul,rev,one,Nat.one_mul,Nat.mul_one]
  exact ⟨by ac_rfl,trivial,by ac_rfl,by ac_rfl⟩

-- Action on proper volume (weight d), proper density (weight -d),
-- and hence Poisson intensity. k=1 also acts on durations and spans.
theorem action (a b v : P) (k : Nat) :
    same (mul (power (mul a b) k) v) (mul (power a k) (mul (power b k) v)) := by
  simp only [same,mul,power,Nat.mul_pow]
  ac_rfl
theorem measure (a v r : P) (k : Nat) :
    same (mul (mul (power a k) v) (mul (power (rev a) k) r)) (mul v r) := by
  simp only [same,mul,power,rev]
  ac_rfl
def moving : P := ⟨443,315,by decide,by decide⟩
def arm : P := ⟨4,3,by decide,by decide⟩
theorem profiles (v r : P) :
    same (mul (mul (power moving 4) v) (mul (power (rev moving) 4) r)) (mul v r) ∧
    same (mul (mul (power arm 4) v) (mul (power (rev arm) 4) r)) (mul v r) :=
  ⟨measure moving v r 4,measure arm v r 4⟩
#print axioms equiv
#print axioms well
#print axioms invWell
#print axioms laws
#print axioms action
#print axioms measure
#print axioms profiles
end Scales
