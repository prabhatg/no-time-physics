import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
open scoped BigOperators
namespace Contact
variable (a b c d v w x y z k g h t r s f u : ℝ)
theorem contact_loss (hv : 0<v) (hw : 0<w) :
    b*(v*x^2+w*y^2-(v*x+w*y)^2/(v+w))=
    b*v*w*(x-y)^2/(v+w) := by
  have e : v+w≠0 := by positivity
  field_simp
  ring
theorem loss_strict (hb : 0<b) (hv : 0<v) (hw : 0<w) (hd : x≠y) :
    0 < b*v*w*(x-y)^2/(v+w) := by
  have p : x-y≠0 := sub_ne_zero.mpr hd
  positivity
theorem covariance_term :
    a*b*((x-y)*(v-w))=a*(x*v*b-x*(b*w)-v*(b*y)+b*(y*w)) := by ring
variable {ι : Type} (F : Finset ι)
theorem pair_cov (p E A : ι → ℝ) (n : ∑ i ∈ F,p i=1) :
    (∑ i ∈ F, ∑ j ∈ F,p i*p j*((E i-E j)*(A i-A j))) =
      2*((∑ i ∈ F,p i*(E i*A i))-(∑ i ∈ F,p i*E i)*(∑ i ∈ F,p i*A i)) := by
  have inner (i : ι) :
      (∑ j ∈ F,p i*p j*((E i-E j)*(A i-A j))) =
      p i*(E i*A i)-(p i*E i)*(∑ j ∈ F,p j*A j)-
      (p i*A i)*(∑ j ∈ F,p j*E j)+p i*(∑ j ∈ F,p j*(E j*A j)) := by
    conv_rhs => lhs;lhs;lhs;rw [← mul_one (p i*(E i*A i)),←n]
    simp only [Finset.mul_sum,←Finset.sum_sub_distrib,←Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intros
    ring
  simp_rw [inner]
  rw [Finset.sum_add_distrib,Finset.sum_sub_distrib,Finset.sum_sub_distrib,
    ←Finset.sum_mul,←Finset.sum_mul,←Finset.sum_mul,n]
  ring
theorem schur :
    h*(k*x^2+2*g*x*s+h*s^2)=(h*k-g^2)*x^2+(h*s+g*x)^2 := by ring
theorem threshold (q : 0<h) (k1 : h*k<g^2) : k-g^2/h<0 := by
  exact sub_neg.mpr ((lt_div_iff₀ q).mpr (by linarith))
theorem dissipate (a1 : a= -k*x-g*s) (a2 : f= -(g*x+h*s)) :
    y*a+(k*x+g*s)*y+(g*x+h*s)*(u*f)= -u*(g*x+h*s)^2 := by
  rw [a1,a2];ring
theorem growth_unique (hp : 0<k) (ht : 0<t) (hx : 0≤x) (hy : x<y) :
    (x^2+k)*(1+t*x)<(y^2+k)*(1+t*y) := by
  apply mul_lt_mul_of_pos_of_nonneg' <;> nlinarith
theorem mode_root (hg : g*y= -(x^2+k)) (hs : h*(1+t*x)*y= -g) :
    h*(1+t*x)*(x^2+k)=g^2 := by
  linear_combination h*(1+t*x)*hg-g*hs
theorem loss_half (e : 2*v=g) : (g-v)^2+v^2=g^2/2 := by rw [←e];ring
theorem sign_switch (a1 : 0<a) (a2 : 0<b) (a3 : a+b<c) :
    0<a+b ∧ a+b-c<0 := by constructor <;> linarith
theorem clock_cancel (h1 : x≠0) (h2 : y≠0) :
    ((x*a)/(y*b))/((x*c)/(y*d))=(a/b)/(c/d) := by
  simp only [div_eq_mul_inv,mul_inv_rev]
  calc
    _ = (x*x⁻¹)*(y*y⁻¹)*(a*b⁻¹*(c*d⁻¹)⁻¹) := by simp only [mul_inv_rev,inv_inv];ring
    _ = _ := by simp [h1,h2,mul_inv_rev]
theorem count_scale (hg : g≠0) (hr : r≠0) :
    (a/g)*(g*t)=a*t ∧ (b/r)*(r*s)=b*s := by constructor <;> field_simp <;> ring
theorem free_many (X Y : ι → ℝ) (hxy : ∀ i ∈ F, Y i<X i)
    (ne : F.Nonempty) (bound : a ≤ ∑ i ∈ F,Y i) :
    0 < (∑ i ∈ F,X i)-a := by
  exact sub_pos.mpr (lt_of_le_of_lt bound (Finset.sum_lt_sum_of_nonempty ne hxy))
end Contact
#print axioms Contact.contact_loss
#print axioms Contact.loss_strict
#print axioms Contact.covariance_term
#print axioms Contact.pair_cov
#print axioms Contact.schur
#print axioms Contact.threshold
#print axioms Contact.dissipate
#print axioms Contact.growth_unique
#print axioms Contact.mode_root
#print axioms Contact.loss_half
#print axioms Contact.sign_switch
#print axioms Contact.clock_cancel
#print axioms Contact.count_scale
#print axioms Contact.free_many
