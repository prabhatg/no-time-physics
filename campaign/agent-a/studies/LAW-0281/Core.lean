import Mathlib.Topology.Order.Real
import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Topology.Order.Compact
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
namespace Spectral
theorem primitive (x F d : ℝ) (ode : 2*x*d=1-(1+x/2)*F) :
    -x*d-(1-F)/2 = (1+x/4)*F-1 := by linarith

-- A descending segment forces negativity somewhere. The right-secant
-- condition follows analytically from P'=K/x^(3/2), x>0.
theorem signChange (P K : ℝ → ℝ) (a b : ℝ) (ab : a < b) (lower : P b < P a)
    (hc : ContinuousOn P (Set.Icc a b))
    (sec : ∀ x ∈ Set.Ico a b, 0 ≤ K x → ∀ c : ℝ, 0 < c →
      ∃ y ∈ Set.Icc a b, P x+c*x < P y+c*y) :
    ∃ x ∈ Set.Ico a b, K x < 0 := by
  let c := (P a-P b)/(2*(b-a))
  have ht := sub_pos.mpr ab
  have hcpos : 0 < c := div_pos (sub_pos.mpr lower) (by linarith)
  have he : c*(2*(b-a))=P a-P b := div_mul_cancel₀ _ (by linarith)
  have ca : a ∈ Set.Icc a b := Set.left_mem_Icc.mpr ab.le
  have cc : ContinuousOn (fun x => P x+c*x) (Set.Icc a b) :=
    hc.add ((continuous_const.mul continuous_id).continuousOn)
  obtain ⟨x,hx,hmax⟩ := isCompact_Icc.exists_isMaxOn ⟨a,ca⟩ cc
  have hxb : x < b := by
    refine lt_of_le_of_ne hx.2 ?_
    intro eq
    have hh : P a+c*a ≤ P x+c*x := hmax ca
    rw [eq] at hh
    linarith
  have hi : x ∈ Set.Ico a b := ⟨hx.1,hxb⟩
  refine ⟨x,hi,lt_of_not_ge ?_⟩
  intro h
  obtain ⟨y,hy,gt⟩ := sec x hi h c hcpos
  exact not_lt_of_ge (show P y+c*y ≤ P x+c*x from hmax hy) gt

theorem noGo (P K : ℝ → ℝ)
    (hc : ∀ a b : ℝ, 0<a → a<b → ContinuousOn P (Set.Icc a b))
    (ir : ∃ a, 0 < a ∧ 0 < P a)
    (uv : ∀ a ε, 0 < a → 0 < ε → ∃ b, a<b ∧ P b < ε)
    (sec : ∀ x b, 0 < x → x<b → 0 ≤ K x → ∀ c : ℝ, 0 < c →
      ∃ y ∈ Set.Ioc x b, P x+c*x < P y+c*y) :
    ∃ x, 0 < x ∧ K x < 0 := by
  obtain ⟨a,ha,h⟩ := ir
  obtain ⟨b,hb,hl⟩ := uv a _ ha h
  have hsec : ∀ x ∈ Set.Ico a b, 0 ≤ K x → ∀ c : ℝ, 0 < c →
      ∃ y ∈ Set.Icc a b, P x+c*x < P y+c*y := by
    intro x hx k c e
    obtain ⟨y,hy,hp⟩ := sec x b (lt_of_lt_of_le ha hx.1) hx.2 k c e
    exact ⟨y,⟨le_trans hx.1 hy.1.le,hy.2⟩,hp⟩
  obtain ⟨x,hx,hk⟩ := signChange P K a b hb hl (hc a b ha hb) hsec
  exact ⟨x,lt_of_lt_of_le ha hx.1,hk⟩

-- Trace decomposition. T=tr h, L=q.h.q in unit-direction coordinates.
theorem projection (s t u v : ℝ) :
    (s-2*u+v^2)-(t-v)^2 = s-t^2-2*u+2*t*v := by ring
def fp (q s t u v : ℝ) := q*(s-t^2)-2*u+2*t*v
theorem nine :
    fp 1 2 0 0 0=2 ∧ fp 1 2 0 0 0=2 ∧ fp 2 4 0 0 0=8 ∧
    fp 2 8 0 0 0=16 ∧ fp 1 1 1 1 1=0 ∧ fp 1 2 0 1 0=0 ∧
    fp 1 1 1 0 0=0 ∧ fp 1 2 2 1 1=0 ∧ fp 2 3 1 5 3=0 := by
  norm_num [fp]
-- Reduced Fourier coefficients after exact simplex summation
noncomputable def axis (s u : ℝ) := (-1+2*s+2*u)/2
noncomputable def diag (u c v : ℝ) := u*(6+18*c-4*v)/12
theorem nineLattice :
    axis 1 (1/2) = 1 ∧ diag (1/2) 1 0 = 1 ∧
    (∀ t : ℝ, 3/2<t → diag (1/t^2) 0 t < 0) := by
  refine ⟨by norm_num [axis],by norm_num [diag],?_⟩
  intro t ht
  exact div_neg_of_neg_of_pos (mul_neg_of_pos_of_neg
    (one_div_pos.mpr (sq_pos_of_pos (by linarith))) (by linarith)) (by norm_num)
theorem weakDerivative (x y k p q c s : ℝ) (pos : 0 < y-x) (hk : 0 ≤ k)
    (hs : 0 < s) (hc : 0 < c)
    (slope : (k*s-c/2)*(y-x) ≤ q-p) : p+c*x < q+c*y := by
  have h := mul_nonneg (mul_nonneg hk hs.le) pos.le
  nlinarith [mul_pos hc pos]
theorem heat (x F B C : ℝ)
    (h : B*x^2=2*x/3+4*(F-1)+x*(F-1))
    (g : C*x^2=(2-3*F)*x/12-(F-1)/2) :
    x/3+B*x^2=4*((1+x/4)*F-1) ∧ -x/3+(B+4*C)*x^2=2*(F-1) := by
  constructor <;> linarith
theorem cross (c s : ℝ) (h : c^2+s^2=1) :
    (1-c)^2+s^2=2*(1-c) := by linarith
theorem star (a b : ℝ) :
    (1-2*a+a^2+b)^2 =
    1-4*a+6*a^2+2*b-4*a^3-4*a*b+a^4+2*b*a^2+b^2 := by ring
theorem traceOnly (C t : ℝ) (ht : t=0) : C*t^2=0 := by rw [ht]; ring
theorem pair (b r c : ℝ) (hb : 0 < b) (hr : r < 1) (hc : c < 1) :
    4*b^2*(r-1)*(1-c) < 0 := by
  have hp : 0 < 4*b^2 := by nlinarith [mul_pos hb hb]
  exact mul_neg_of_neg_of_pos (mul_neg_of_pos_of_neg hp (sub_neg.mpr hr)) (sub_pos.mpr hc)
theorem mixed (a b x y : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hx : 0 < x) (hy : 0 < y) : 0 < a*x+b*y :=
  add_pos (mul_pos ha hx) (mul_pos hb hy)
end Spectral
#print axioms Spectral.primitive
#print axioms Spectral.signChange
#print axioms Spectral.noGo
#print axioms Spectral.projection
#print axioms Spectral.nine
#print axioms Spectral.nineLattice
#print axioms Spectral.heat
#print axioms Spectral.cross
#print axioms Spectral.star
#print axioms Spectral.traceOnly
#print axioms Spectral.pair
#print axioms Spectral.mixed
#print axioms Spectral.weakDerivative

namespace Spectral
theorem jensen (x : ℝ) : (12-x)*(4+x) ≤ 64 := by nlinarith [sq_nonneg (x-4)]
theorem resolvent (x y m : ℝ) (h : x ≤ y) (hm : 0 ≤ m) :
    x*(y+m) ≤ y*(x+m) := by nlinarith [mul_nonneg (sub_nonneg.mpr h) hm]
theorem overshoot (x h a : ℝ) (hh : h < 0)
    (ha : 0 < a) (hp : 0 < a*x+h) : 1/a < x/(a*x+h) := by
  apply (div_lt_div_iff₀ ha hp).mpr
  linarith
theorem incompatible (D : ℝ → ℝ) (C x : ℝ) (hx : 0 < x)
    (hi : C < D x) (h : ∀ u v, 0 < u → u < v → D u ≤ D v)
    (lim : ∀ a b, C < a → ∃ y, b < y ∧ D y < a) : False := by
  obtain ⟨y,hy,l⟩ := lim (D x) x hi
  exact (not_lt_of_ge (h x y hx hy)) l
#print axioms jensen
#print axioms resolvent
#print axioms overshoot
#print axioms incompatible
end Spectral
