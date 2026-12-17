import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Matched

theorem flux (a b c d : ℝ) (h : c^2+d^2=1) :
    (a*c-b*d)^2+(a*d+b*c)^2=a^2+b^2 := by
  calc
    _ = (a^2+b^2)*(c^2+d^2) := by ring
    _ = _ := by rw [h, mul_one]

theorem split (a b : ℝ) (h : a^2+b^2=1) :
    ((1+a)^2+b^2)/4 + ((1-a)^2+b^2)/4 = 1 := by linarith

theorem two (a b c d k : ℝ) (ha : 0<a) (hb : 0<b)
    (he : a+b=c+d) (hp : a+b=k*a*b) (hq : c+d=k*c*d) :
    (a=c ∧ b=d) ∨ (a=d ∧ b=c) := by
  have hk : k ≠ 0 := by
    intro h
    rw [h] at hp
    linarith
  have hm : a*b=c*d := by
    apply mul_left_cancel₀ hk
    linarith
  have hh : (a-c)*(a-d)=0 := by
    linarith [congrArg (fun t : ℝ => a*t) he]
  rcases mul_eq_zero.mp hh with h|h
  · exact Or.inl ⟨by linarith, by linarith⟩
  · exact Or.inr ⟨by linarith, by linarith⟩

def re (k y d : ℝ) := y^3-k*d*y
def im (s y d : ℝ) := d-s*y^2

theorem three (s k y u v : ℝ) (hs : 1<s*k) (hy : y≠0)
    (h : re k y u * im s y v = re k y v * im s y u) :
    u=v := by
  have hx : y^3*(1-s*k) ≠ 0 :=
    mul_ne_zero (pow_ne_zero _ hy) (by linarith)
  apply sub_eq_zero.mp
  apply mul_left_cancel₀ hx
  rw [mul_zero]
  unfold re im at h
  linarith

theorem phase (p : ℝ) (h : 250*p=81) : p-1/5=31/250 := by linarith

theorem decision (p q : ℝ) (h : p≤1/5+1/20) (g : 81/250-1/20≤q) :
    p<q := by linarith

theorem energy (u v m p : ℝ) (h : (u-v)*p=m-v) :
    p*u+(1-p)*v=m := by linarith

#print axioms flux
#print axioms split
#print axioms two
#print axioms three
#print axioms phase
#print axioms decision
#print axioms energy
end Matched
