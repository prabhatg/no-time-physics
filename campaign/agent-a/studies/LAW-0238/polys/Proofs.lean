import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Topology.Algebra.Order.Field
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open Filter Topology
namespace Stress

noncomputable section
def action (u v x y z t : ℝ) : ℝ :=
 x*y+x*z+y*z+t*(x+y+z)-u*(x*y*z+t*(x*y+x*z+y*z))+v*t*x*y*z
def V (A B x y z : ℝ) : ℝ :=
 x+y+z+A*(x*y+x*z+y*z)+B*x*y*z
def J (A B d : ℝ) : ℝ := 1+2*A*d+B*d^2
def W (A B t d : ℝ) : ℝ := 1+A*(t+d)+B*t*d

theorem leafStretch (u v x y z t l : ℝ) (hl : l ≠ 0) :
 l * action u v x y z ((1+t)/l-1) - action u v x y z t =
 -(l-1) * V (-1-u) (u+v) x y z := by
 unfold action V
 field_simp
 ring

theorem inverseStretch (u v x y z t l : ℝ) (hx : 1+x ≠ 0) (hy : 1+y ≠ 0)
 (hz : 1+z ≠ 0) :
 action u v x y z (l*(1+t)-1) - action u v x y z t =
 -(l-1)*(1+t)*(1+x)*(1+y)*(1+z)*
 V (1-(-1-u)) (1-2*(-1-u)+(u+v)) (-x/(1+x)) (-y/(1+y)) (-z/(1+z)) := by
 unfold action V
 field_simp
 ring

theorem dualInvolution (A B : ℝ) :
 1-(1-A)=A ∧ 1-2*(1-A)+(1-2*A+B)=B := by constructor <;> ring

theorem isotropic (A B d t : ℝ) :
 V A B d d d = 3*d+3*A*d^2+B*d^3 ∧
 V A B t d d - V A B d d d = (t-d)*J A B d ∧
 W A B t d = J A B d+(t-d)*(A+B*d) := by
 unfold V J W
 exact ⟨by ring,by ring,by ring⟩

theorem temporal (j J v : ℝ) (hj : J ≠ 0) (he : 3*J*(v+j)=0) :
 v+j=0 := (mul_eq_zero.mp he).resolve_left (mul_ne_zero (by norm_num) hj)

theorem fermi (a b X D x y J W U V w α s j v dj dd : ℝ)
 (hb : b≠0) (hj : J≠0)
 (tem : 3*J*(v+j)=0) (der : dj= -dd)
 (spa : J*(2*U+α*(a-b)-dj)+W*(4*V-2*w)-2*s*j*(v+j)=0)
 (ham : b*(b^2*X-x)=6*(w-2*V))
 (ric : b*(a*b*D-y)=3*(dd+2*U+α*(a-b))) :
 2*W*(x-b^2*X)-2*J*(y-a*b*D)=0 := by
 rw [temporal j J v hj tem,der] at spa
 apply mul_left_cancel₀ hb
 linear_combination -2*W*ham+2*J*ric+6*spa

theorem rightEliminate (a r q D H κ g e : ℝ) (hr : r≠0) (hk : g+κ≠0)
 (eq : a*r*q*(D-H)=κ*(2*a*r-a*q-r*q))
 (right : r*D=g) (ref : q*H=g) (eff : e*(g+κ)=κ*g) :
 a*q*(D-H)=e*(a-q) := by
 apply mul_left_cancel₀ (mul_ne_zero hr hk)
 linear_combination g*eq + a*q*κ*right - a*r*κ*ref - r*(a-q)*eff

theorem leftEliminate (a q D H g e k s : ℝ)
 (right : a*q*(D-H)=e*(a-q))
 (left : a*D+k*(a-s)=g)
 (den : q*H+e+q*k≠0) :
 a=q*(g+e+k*s)/(q*H+e+q*k) := by
 apply (eq_div_iff den).2
 linear_combination q*left-right

def residual (A B θ T t d x y : ℝ) : ℝ :=
 2*W A B t d*(3*T+x)-2*J A B d*(3*θ*T/2+y)

theorem load (A B θ T t d x y : ℝ) :
 residual A B θ T t d x y =
 3*T*(2*W A B t d-θ*J A B d) + residual A B θ 0 t d x y := by
 unfold residual
 ring

theorem jacobian (A B θ T t d dt dd : ℝ) (x y : ℝ → ℝ) (dx dy : ℝ)
 (hx : HasDerivAt x dx 0) (hy : HasDerivAt y dy 0) :
 HasDerivAt (fun h => residual A B θ T (t+h*dt) (d+h*dd) (x h) (y h))
 (6*T*(dt*(A+B*d)+dd*((A+B*t)-θ*(A+B*d)))+
   2*((dt*(A+B*d)+dd*(A+B*t))*x 0+W A B t d*dx)-
   2*(2*dd*(A+B*d)*y 0+J A B d*dy)) 0 := by
 have ht := (hasDerivAt_const (0 : ℝ) t).add ((hasDerivAt_id' (0 : ℝ)).mul_const dt)
 have hd := (hasDerivAt_const (0 : ℝ) d).add ((hasDerivAt_id' (0 : ℝ)).mul_const dd)
 have hw := ((hasDerivAt_const (0 : ℝ) (1 : ℝ)).add ((ht.add hd).const_mul A)).add
   ((ht.const_mul B).mul hd)
 have hj := ((hasDerivAt_const (0 : ℝ) (1 : ℝ)).add (hd.const_mul (2*A))).add
   ((hd.mul hd).const_mul B)
 have hv := ((hw.const_mul 2).mul ((hasDerivAt_const (0 : ℝ) (3*T)).add hx)).sub
   ((hj.const_mul 2).mul ((hasDerivAt_const (0 : ℝ) (3*θ*T/2)).add hy))
 unfold residual W J
 simp only [pow_two]
 apply hv.congr_deriv
 ring

theorem normalize (a b X Y θ : ℝ) (ha : a≠0) (hb : b≠0) :
 -1/(a*b^3)*(6*(-a^2)*X) = 6*a*X/b^3 ∧
 -1/(3*a*b^3)*(6*(-b^2)*(Y-θ*X)) = 2*(Y-θ*X)/(a*b) := by
 constructor <;> field_simp <;> ring

theorem affineLimit (T L R : ℕ → ℝ) (l C : ℝ) (ht : Tendsto T atTop atTop)
 (hl : Tendsto L atTop (𝓝 l)) (bound : ∀ᶠ i in atTop, |R i| ≤ C) :
 Tendsto (fun i => (T i * L i + R i)/T i) atTop (𝓝 l) := by
 have pos := ht.eventually (eventually_gt_atTop 0)
 have hr : Tendsto (fun i => R i / T i) atTop (𝓝 0) := by
   refine (tendsto_zero_iff_abs_tendsto_zero _).mpr ?_
   refine squeeze_zero' (Eventually.of_forall (fun i => abs_nonneg _)) ?_
     ((tendsto_const_nhds (x := C)).div_atTop ht)
   filter_upwards [pos,bound] with i hi hc
   simp only [Function.comp_apply, abs_div, abs_of_pos hi]
   exact div_le_div_of_nonneg_right hc hi.le
 have hs := hl.add hr
 rw [add_zero] at hs
 apply hs.congr'
 filter_upwards [pos] with i hi
 field_simp
 ring

theorem denseBalance (T Wf Jf R : ℕ → ℝ) (w j C θ : ℝ)
 (ht : Tendsto T atTop atTop)
 (hw : Tendsto Wf atTop (𝓝 w)) (hj : Tendsto Jf atTop (𝓝 j))
 (hR : ∀ᶠ i in atTop, |R i| ≤ C)
 (eq : ∀ᶠ i in atTop, T i*(3*(2*Wf i-θ*Jf i))+R i=0) :
 2*w=θ*j := by
 have h := affineLimit T _ R _ C ht
   (((hw.const_mul 2).sub (hj.const_mul θ)).const_mul 3) hR
 have hz : Tendsto (fun i => (T i*(3*(2*Wf i-θ*Jf i))+R i)/T i) atTop (𝓝 0) := by
   apply tendsto_const_nhds.congr'
   filter_upwards [eq] with i hi
   rw [hi,zero_div]
 linarith [tendsto_nhds_unique h hz]

theorem scalarLimits (T a b X Y RK RG : ℕ → ℝ) (θ A B x y C : ℝ)
 (ht : Tendsto T atTop atTop)
 (ha : Tendsto a atTop (𝓝 A)) (hb : Tendsto b atTop (𝓝 B))
 (hx : Tendsto X atTop (𝓝 x)) (hy : Tendsto Y atTop (𝓝 y))
 (ha0 : A≠0) (hb0 : B≠0)
 (hk : ∀ᶠ i in atTop, |RK i| ≤ C) (hg : ∀ᶠ i in atTop, |RG i| ≤ C) :
 Tendsto (fun i => (T i*(6*a i*X i/b i^3)+RK i)/T i) atTop (𝓝 (6*A*x/B^3)) ∧
 Tendsto (fun i => (T i*(2*(Y i-θ*X i)/(a i*b i))+RG i)/T i) atTop (𝓝 (2*(y-θ*x)/(A*B))) := by
 constructor
 · exact affineLimit T _ RK _ C ht
    (((ha.const_mul 6).mul hx).div (hb.pow 3) (pow_ne_zero _ hb0)) hk
 · exact affineLimit T _ RG _ C ht
    (((hy.sub (hx.const_mul θ)).const_mul 2).div (ha.mul hb) (mul_ne_zero ha0 hb0)) hg

theorem remainder (T L R C ε : ℝ) (hr : |R| ≤ C) (he : C < T*ε)
 (ht : 0<T) :
 |(T*L+R)/T-L| < ε := by
 rw [show (T*L+R)/T-L=R/T by field_simp, abs_div, abs_of_pos ht]
 exact (div_lt_iff₀ ht).mpr (by linarith)

theorem sign (A B a b θ : ℝ)
 (hj : 0<J A B (b-1)) (hb : 2*W A B (a-1) (b-1)=θ*J A B (b-1))
 (hk : 0<A+B*(b-1)) (hg : 0<A+B*(a-1)-θ*(A+B*(b-1)))
 (ht : 1≤θ) (ht' : θ<2) : a<b ∧ B<0 := by
 have hw := (isotropic A B (b-1) (a-1)).2.2
 have h : 2*(a-b)*(A+B*(b-1))=(θ-2)*J A B (b-1) := by linarith
 have h1 : a<b := by
   by_contra! hh
   have hl := mul_nonneg (sub_nonneg.mpr hh) hk.le
   linarith [mul_neg_of_neg_of_pos (sub_neg.mpr ht') hj]
 refine ⟨h1,?_⟩
 by_contra! hp
 linarith [mul_nonpos_of_nonneg_of_nonpos hp (sub_nonpos.mpr h1.le),
    mul_nonneg (sub_nonneg.mpr ht) hk.le]

theorem static (A B d : ℝ) (hf : 2*W A B 0 d=J A B d)
 (hj : 0<J A B d) : B*d^2=1 ∧ (A+B*d)*(-B*d)<0 := by
 unfold W J at *
 have hb : B*d^2=1 := by linarith
 have hp : 0<B := by
   by_contra! hh
   linarith [mul_nonpos_of_nonpos_of_nonneg hh (sq_nonneg d)]
 have hd : 0 < d*(A+B*d) := by linarith
 exact ⟨hb,by linarith [mul_pos hp hd]⟩

theorem movingExample :
 2*W 1 (-1) (-1/2) 0=J 1 (-1) 0 ∧ 0<J 1 (-1) 0 ∧
 0<(1:ℝ)+(-1)*0 ∧ 0<(1:ℝ)+(-1)*(-1/2)-(1+(-1)*0) := by
 unfold W J
 norm_num

theorem marginal :
 2*W 1 0 (-1/2) 0=J 1 0 0 ∧ 0<J 1 0 0 ∧
 (1:ℝ)+0*(-1/2)-(1+0*0)=0 := by
 unfold W J
 norm_num
#print axioms leafStretch
#print axioms inverseStretch
#print axioms dualInvolution
#print axioms isotropic
#print axioms temporal
#print axioms fermi
#print axioms rightEliminate
#print axioms leftEliminate
#print axioms load
#print axioms jacobian
#print axioms normalize
#print axioms affineLimit
#print axioms denseBalance
#print axioms scalarLimits
#print axioms remainder
#print axioms sign
#print axioms static
#print axioms movingExample
#print axioms marginal
end
end Stress
