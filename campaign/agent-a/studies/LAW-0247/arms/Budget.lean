import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Budget
noncomputable section

-- Every unit-phase difference is a contraction on bounded records.
theorem contract (x y z : ℂ) (R : ℝ) (hx : ‖x‖ ≤ R) (hy : ‖y‖ ≤ R)
    (hz : ‖z‖ = 1) : ‖(x-z*y)/2‖ ≤ R := by
  rw [norm_div, Complex.norm_two]
  have h := norm_sub_le x (z*y)
  rw [norm_mul,hz] at h
  linarith

theorem baseline (d t u : ℝ) :
    (d+t+4*u)^4-4*(d+t+3*u)^4+6*(d+t+2*u)^4-4*(d+t+u)^4+(d+t)^4
    - ((d+4*u)^4-4*(d+3*u)^4+6*(d+2*u)^4-4*(d+u)^4+d^4)=0 := by ring

structure Quad where
  a : ℂ
  b : ℂ
  c : ℂ

def Q (p : Quad) (d : ℂ) := p.a*d^2+p.b*d+p.c

def step (t u v : ℂ) (p : Quad) : Quad :=
  ⟨(u-v)/2*p.a, (u-v)/2*p.b+u*t*p.a,
   ((u-v)*p.c+u*t*p.b+u*t^2*p.a)/2⟩

theorem action (t u v d : ℂ) (p : Quad) :
    Q (step t u v p) d = (u*Q p (d+t) - v*Q p d)/2 := by
  simp only [step,Q]
  ring

theorem wipe (t u : ℂ) (p : Quad) :
    step t u u (step t u u (step t u u p)) = ⟨0,0,0⟩ := by simp [step]

theorem extract (u d : ℂ) (p : Quad) (h : ‖u‖ = 1) :
    ‖Q (step (-1) u u (step (-1) u u p)) d‖ = ‖p.a‖/2 := by
  have e : Q (step (-1) u u (step (-1) u u p)) d = u^2*p.a/2 := by
    simp only [step,Q]
    ring
  rw [e,norm_div,norm_mul,norm_pow,h,Complex.norm_two,one_pow,one_mul]

structure Tap where
  t : ℂ
  u : ℂ
  v : ℂ

def taps : List Tap → Quad → Quad
  | [], p => p
  | h::l, p => step h.t h.u h.v (taps l p)

def gain : List Tap → ℝ
  | [] => 1
  | h::l => (‖h.u-h.v‖ / 2) * gain l

theorem response (l : List Tap) (p : Quad) :
    ‖(taps l p).a‖ = gain l * ‖p.a‖ := by
  induction l with
  | nil => simp [gain,taps]
  | cons h l ih =>
    simp only [taps,step,gain,norm_mul,norm_div,Complex.norm_two,ih,mul_assoc]

theorem fractionGap (s t b d : ℝ) (hs : 0 ≤ s) (ht : 0 ≤ t)
    (hsb : s ≤ b) (htb : t ≤ b) (h0 : 0 ≤ d) (hd : d ≤ s-t) :
    d/(1+b)^2 ≤ s/(1+s)-t/(1+t) := by
  have hb := hs.trans hsb
  have hsb' : 0 < 1+s := by linarith
  have htb' : 0 < 1+t := by linarith
  have hbb' : 0 < 1+b := by linarith
  have P : (1+s)*(1+t) ≤ (1+b)^2 := by
    rw [pow_two]
    exact mul_le_mul (by linarith) (by linarith) htb'.le hbb'.le
  have e : s/(1+s)-t/(1+t) = (s-t)/((1+s)*(1+t)) := by
    field_simp
    ring
  rw [e]
  exact div_le_div₀ (h0.trans hd) hd (mul_pos hsb' htb') P

theorem speed (b v r : ℝ) (hr : r ≠ 0) : (r*b)/(r*v) = b/v := by
  exact mul_div_mul_left b v hr

end
end Budget
#print axioms Budget.contract
#print axioms Budget.baseline
#print axioms Budget.action
#print axioms Budget.wipe
#print axioms Budget.extract
#print axioms Budget.response
#print axioms Budget.fractionGap
#print axioms Budget.speed
