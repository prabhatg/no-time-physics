import Mathlib.MeasureTheory.Integral.Bochner.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Data.Real.Basic
open MeasureTheory
noncomputable section
namespace Transfer
def poly (s : ℝ) := (1+s)*(1+4*s)*(1+16*s)
def f (s : ℝ) := 3/((1+s)*(1+4*s))
theorem gap (s : ℝ) (h : 0≤s) :
    16*f (4*s) - f s = 45 / poly s := by
  unfold f poly
  field_simp
  ring

theorem factor (a z b : ℝ) (ha : 0≤a) (hb : 0<b) :
    2*a^2*(z+1/2)/(b^2+a^2*z^2) ≤ a/b+a^2/b^2 := by
  have h : 0<b^2+a^2*z^2 := by positivity
  have k : 2*a*z*b≤ b^2+a^2*z^2 := by nlinarith [sq_nonneg (a*z-b)]
  have h1 := mul_le_mul_of_nonneg_right k (show 0≤a*b by positivity)
  rw [show a/b+a^2/b^2=(a*b+a^2)/b^2 by field_simp; ring]
  rw [div_le_div_iff₀ h (by positivity)]
  nlinarith [sq_nonneg (a^2*z)]

theorem margin (b : ℝ) (h : 10≤b) : 7/b+21/b^2≤1 := by
  have hb : 0<b := by linarith
  rw [show 7/b+21/b^2=(7*b+21)/b^2 by field_simp; ring, div_le_iff₀ (by positivity)]
  nlinarith

theorem bound {Ω : Type} [MeasurableSpace Ω] (μ : Measure Ω)
    (S K : Ω → ℝ) (hs : ∀ w, 0≤S w)
    (hp : Integrable (fun w => f (S w)) μ)
    (hq : Integrable (fun w => f (4*S w)) μ)
    (hk : Integrable K μ) (e : ∀ w, K w ≤ 1 / poly (S w)) :
    (∫ w, K w ∂μ) ≤ (16*(∫ w, f (4*S w) ∂μ) - (∫ w, f (S w) ∂μ))/45 := by
  have t : ∀ w, 45*K w ≤ 16*f (4*S w)-f (S w) := by
    intro w
    rw [gap (S w) (hs w)]
    linarith [mul_le_mul_of_nonneg_left (e w) (by norm_num : (0:ℝ)≤45),
      show (45:ℝ)*(1/poly (S w))=45/poly (S w) by ring]
  have i := integral_mono (hk.const_mul 45) ((hq.const_mul 16).sub hp) t
  change (∫ w, 45*K w ∂μ) ≤ ∫ w, 16*f (4*S w)-f (S w) ∂μ at i
  rw [integral_sub (hq.const_mul 16) hp, integral_const_mul,integral_const_mul] at i
  linarith

theorem residues (q s w : ℝ) (h : 0<q) (g : 0<s) :
    -(q^2*w/(s+q))/q = s*w/(s+q)-w := by field_simp; ring

theorem born (x : ℝ) : 1-(2-x)*x=(x-1)^2 := by ring

theorem rank (w u v : ℝ) : (w*u*v)^2=(w*u^2)*(w*v^2) := by ring

theorem chord (h r v a t : ℝ) :
    (2*h*v-r^2)+(2*h*(t-v+a)-r^2)+2*r^2=2*h*(t+a) := by ring

theorem mixed (h r x y l v u t : ℝ) :
    ((2*h*v-r^2)+(2*h*(t-v+x+l)-r^2))+
    ((2*h*u-r^2)+(2*h*(t-u+y-l)-r^2))-4*h*t+(2*r)^2=2*h*(x+y) := by ring

theorem beat (h p t omega d x : ℝ) (ht : 0<t) (hb : 2*h*omega=p*t)
    (hd : d=2*h*x) : -(omega*t)*(d/t^2) = -p*x := by
  rw [hd]
  field_simp
  nlinarith [congrArg (fun m : ℝ => m*x) hb]

theorem slope (s b w : ℝ) (hs : 0<s) (h : 0<b) (hw : 0≤w)
    (k : ℝ) (hk : b^2*s*k≤2) : w*k ≤ 2*(w/s)/b^2 := by
  rw [show 2*(w/s)/b^2=2*w/(s*b^2) by field_simp, le_div_iff₀ (by positivity)]
  nlinarith [mul_le_mul_of_nonneg_left hk hw]

theorem pulse (s q w : ℝ) (hs : 0<s) (hq : 0<q) :
    (s*w/(q+s))*(s^2*w/(q+s))=s^3*w^2/(q+s)^2 := by
  field_simp
  ring
#print axioms gap
#print axioms factor
#print axioms margin
#print axioms bound
#print axioms residues
#print axioms born
#print axioms rank
#print axioms chord
#print axioms mixed
#print axioms beat
#print axioms slope
#print axioms pulse
end Transfer
