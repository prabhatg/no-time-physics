import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace Atom

-- The identity residual on a ray has linear coefficient a-1.
-- The two remainder bounds and a sequence of arbitrarily small momenta
-- give this Archimedean estimate for all positive error tolerances.
theorem boostLimit (a : ℝ) (h : ∀ e : ℝ, 0<e → |a-1| ≤ e) : a=1 := by
  by_contra hn
  have h0 := abs_pos.mpr (sub_ne_zero.mpr hn)
  linarith [h (|a-1|/2) (by positivity)]

theorem boostRay (a c : ℝ) (hc : 0<c)
    (h : ∀ p : ℝ, 0<p → p<1 → |(a-1)*p|≤c*p^2) : a=1 := by
  apply boostLimit
  intro e he
  let p := min (1/2 : ℝ) (e/c)
  have hp : 0<p := lt_min (by norm_num) (by positivity)
  have h1 : p<1 := lt_of_le_of_lt (min_le_left _ _) (by norm_num)
  have h2 : p*c≤e := (le_div_iff₀ hc).mp (min_le_right _ _)
  have H := h p hp h1
  rw [abs_mul,abs_of_pos hp] at H
  apply le_of_mul_le_mul_right _ hp
  nlinarith [mul_le_mul_of_nonneg_right h2 hp.le]

theorem twoSlopes (a b : ℝ) (ha : a=1) (hb : b=1) :
    2*a*b/(a+b)=1 ∧ (1-2*a*b/(a+b))/(1+2*a*b/(a+b))=0 := by
  subst a; subst b; constructor <;> ring

theorem defect (a b : ℝ) (h : 2*a*b/(a+b)<1) : a≠1 ∨ b≠1 := by
  by_contra! h0
  linarith [(twoSlopes a b h0.1 h0.2).1]

theorem quartic (p eta : ℝ) :
    (2*p+4*eta*p^3)/2-p=2*eta*p^3 := by ring

theorem laue (surf flux stress : ℝ) (div : surf=flux+stress)
    (stationary : flux=0) (closed : surf=0) : stress=0 := by linarith

theorem tolman (E xx yy zz : ℝ) :
    E+xx+yy+zz=E ↔ xx+yy+zz=0 := by constructor <;> intro h <;> linarith

theorem virial (T V B : ℝ) (h : 2*T+V=0) (e : T+V= -B) :
    T=B ∧ V= -2*B := by constructor <;> linarith

theorem closure (m1 m2 a1 a2 R f : ℝ)
    (h : R*f=m2*a2-m1*a1) :
    (R-1)*f-m2*(a2-1)+m1*(a1-1)=m2-m1-f := by linarith

theorem boundError (m1 m2 a1 a2 R f e : ℝ)
    (hm1 : 0<m1) (hm2 : 0<m2) (hf : 0<f)
    (h : R*f=m2*a2-m1*a1) (h1 : 1-e≤a1) (h2 : a2≤1+e)
    (hr : 1-e≤R) : (f-(m2-m1))/(m1+m2+f)≤e := by
  apply (div_le_iff₀ (by positivity : 0<m1+m2+f)).mpr
  nlinarith [mul_le_mul_of_nonneg_left h1 hm1.le,
    mul_le_mul_of_nonneg_left h2 hm2.le,mul_le_mul_of_nonneg_right hr hf.le]

theorem equalFall (C A R e : ℝ) (hc : 0<C)
    (h : R=A*C) (hr : 1-e≤R) (ha : A≤1+e) :
    (1-C)/(1+C) ≤ e := by
  apply (div_le_iff₀ (by positivity : 0<1+C)).mpr
  nlinarith [mul_le_mul_of_nonneg_right ha hc.le]

theorem atomic (B G M F r : ℝ) :
    (G-r*B)*M-G*(M-2*F*B)=(2*F*G-r*M)*B := by ring

theorem drift (u v rho : ℝ) (h : u= -1/8) (g : v= -100/2673) (a : ℝ) :
    1+a+(4+8*a)*u+12*v*rho=1/2-400*rho/891 := by
  rw [h,g]; ring

theorem faceSplit (c s : ℝ) :
   ((4*s-(1/2+12*c/5))/3)-((4*s-(1/2+24*c/5))/3)=4*c/5 := by ring

theorem signedFace (m x y a b : ℝ) (hm : 0<m) (hx : x<0) (hy : y<0)
    (ha : 0<a) (hb : 0<b) : 0 < -(4/5)*m*(x/a^2+y/b^2) := by
  have h1 := div_neg_of_neg_of_pos hx (pow_pos ha 2)
  have h2 := div_neg_of_neg_of_pos hy (pow_pos hb 2)
  exact mul_pos_of_neg_of_neg (by nlinarith) (by linarith)

theorem stationary (r t g c a : ℝ) (hg : 0<g)
    (h : c^2<g*a) (ht : t≠0) : 0<g*r^2-2*c*r*t+a*t^2 := by
  have hh := mul_pos (sub_pos.mpr h) (sq_pos_of_ne_zero ht)
  apply pos_of_mul_pos_right _ hg.le
  nlinarith [sq_nonneg (g*r-c*t)]

theorem temple (E u t v : ℝ) (h : u<t)
    (hv : (u-E)*(t-u)≤v) : u-v/(t-u)≤E := by
  have hh := (le_div_iff₀ (sub_pos.mpr h)).mpr hv
  linarith

theorem heavyFactor (d p w : ℝ) (h : w^2=(1+d)^2+p) :
    (1+p-(w-d)^2)*((1+2*d)^2+p-(w-d)^2)-(2*d)^2*p=0 := by
  have hp : p=w^2-(1+d)^2 := by linarith
  rw [hp]; ring

theorem pairThreshold (k d : ℝ) (hd : 0<d) :
    4*(1+d)^2+k^2 ≤ (k+2*d)^2 ↔ 2+1/d≤k := by
  have h2 : 2+1/d≤k ↔ 1/d≤k-2 := by constructor <;> intro h <;> linarith
  rw [h2,div_le_iff₀ hd]
  constructor <;> intro h <;> nlinarith

theorem tripleThreshold (d w k : ℝ) (h : w^2=(1+d)^2+k^2) :
    9*(1+d)^2+k^2 ≤ (w+2*d)^2 ↔ 2*(1+d)^2-d^2≤d*w := by
  constructor <;> intro e <;> nlinarith

theorem gapTrade (d : ℝ) (hd : 0<d) : (2+1/d-2)*(2*d)=2 := by
  field_simp; ring

theorem photon (d K W : ℝ) :
    let V := K+2*d-W
    let L := 1+d
    (W+L)*(V+L)-(W*V-((K+2*d)^2-K^2-2*L^2)/2)-d*(W+V+2*L) =
       K*(1+2*d) := by dsimp; ring

theorem noPair (p q e f : ℝ) (h1 : p<e) (h2 : q<f) : p+q<e+f := by linarith

theorem noTriple (b c e f g E : ℝ) (h1 : E-e≤b+c) (h2 : b<f) (h3 : c<g)
    : E<e+f+g := by linarith

theorem density (x k t : ℝ) : (k*(x*t^3))^2=k^2*x^2*t^6 := by ring

theorem timeScale (f T : ℝ) : (2*f)*(T/2)=f*T := by ring
theorem lengthScale (r q : ℝ) : (2*r)*(q/2)=r*q := by ring
end Atom
#print axioms Atom.boostLimit
#print axioms Atom.boostRay
#print axioms Atom.twoSlopes
#print axioms Atom.defect
#print axioms Atom.quartic
#print axioms Atom.laue
#print axioms Atom.tolman
#print axioms Atom.virial
#print axioms Atom.closure
#print axioms Atom.boundError
#print axioms Atom.equalFall
#print axioms Atom.atomic
#print axioms Atom.drift
#print axioms Atom.faceSplit
#print axioms Atom.signedFace
#print axioms Atom.stationary
#print axioms Atom.temple
#print axioms Atom.heavyFactor
#print axioms Atom.pairThreshold
#print axioms Atom.tripleThreshold
#print axioms Atom.gapTrade
#print axioms Atom.photon
#print axioms Atom.noPair
#print axioms Atom.noTriple
#print axioms Atom.density
#print axioms Atom.timeScale
#print axioms Atom.lengthScale
