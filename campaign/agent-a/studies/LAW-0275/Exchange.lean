import Mathlib.Data.Real.Archimedean
import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Exchange
-- Reduced Planck units. Count volume is in units of a single cell.
theorem uncertainty (σ r : ℝ) (hs : 0 < σ) (h : 1 ≤ 2*σ*r) :
    1/(2*σ) ≤ r := by
  rw [div_le_iff₀ (by positivity)]
  nlinarith
theorem scaling (v σ k : ℝ) (hs : σ^2=v) (hk : 2*σ*k=1) :
    4*v*k^2=1 := by
  rw [← hs]
  nlinarith [congrArg (fun x : ℝ => x^2) hk]
theorem compensate (dΛ dR h p : ℝ) (hc : dR= -3*h) (hx : 3*p= -dΛ) :
    dR+dΛ= -3*(h+p) := by linarith
theorem strict (dΛ dR h : ℝ) (hc : dR= -3*h) (hx : dR+dΛ= -3*h) :
    dΛ=0 := by linarith
theorem cold (dΛ dC C : ℝ) (hc : dC+3*C= -dΛ) :
    dC+dΛ= -3*C := by linarith
-- Flat Friedmann and Raychaudhuri in N=log a, F=H², M²=1.
theorem tracefree (dΛ dR h dF p : ℝ) (hF : 3*dF=dR+dΛ)
    (hc : dR= -3*h) (hx : 3*p= -dΛ) : dF= -(h+p) := by linarith
theorem exchangeable (n v c : ℝ) :
    n*v+n*(n-1)*c = n*(v-c)+n^2*c := by ring
theorem elastic (x b g : ℝ) (hs : (g+b)^2=b^2+x^2) :
    x^2=g*(g+2*b) := by nlinarith
theorem slope_floor (m X e u b : ℝ) (mx : 0 ≤ X) (xx : X ≤ 1)
    (eu : 1 ≤ e) (up : 0 ≤ u) (bm : 3/2 ≤ b) :
    (1-X)*(3/2-m)+X*(u-4*m)/4 ≤ (1-X)*b+X*e*u/4-m := by
  have h : 0 ≤ X*((e-1)*u) := by
    exact mul_nonneg mx (mul_nonneg (by linarith) up)
  nlinarith [mul_nonneg (show 0 ≤ 1-X by linarith) (show 0 ≤ b-3/2 by linarith)]
theorem log_gap (n m u U h g : ℝ) (hn : m ≤ n) (hu : 0 ≤ u)
    (hh : 0 ≤ h) (hg : 0 ≤ g) (hb : u ≤ U) :
    -U*h ≤ u*(n-m+g-h) := by
  nlinarith [mul_nonneg hu (show 0 ≤ n-m+g by linarith)]
-- General upper bound on a ratio from two regular fixed point equations.
theorem compare {ι : Type} (F G B C T S : ι → ℝ) (δ : ℝ)
    (f : ∀ i, F i=B i+T i) (g : ∀ i, G i=C i+S i)
    (pos : ∀ i, 0 < G i) (ord : ∀ i, B i ≤ C i)
    (hd : 0 < δ) (lower : ∀ i, δ*G i ≤ C i)
    (bound : BddAbove (Set.range (fun i => F i/G i)))
    (op : ∀ r : ℝ, 1 ≤ r → (∀ i, F i ≤ r*G i) → ∀ i, T i ≤ r*S i) :
    ∀ i, F i ≤ G i := by
  let M := Set.range (fun i => F i/G i)
  let r := sSup M
  have hr (i : ι) : F i/G i ≤ r := le_csSup bound (Set.mem_range_self i)
  intro j
  by_cases h : r ≤ 1
  · simpa using (div_le_iff₀ (pos j)).mp ((hr j).trans h)
  have rl : 1 < r := lt_of_not_ge h
  have t := op r rl.le (fun i => (div_le_iff₀ (pos i)).mp (hr i))
  have hs : r ≤ r-(r-1)*δ := by
    apply csSup_le (show M.Nonempty from ⟨_,Set.mem_range_self j⟩)
    rintro _ ⟨i,rfl⟩
    rw [div_le_iff₀ (pos i)]
    have hm := mul_le_mul_of_nonneg_left (lower i) (sub_nonneg.mpr rl.le)
    have hx := congrArg (fun x : ℝ => r*x) (g i)
    dsimp at hx
    nlinarith [ord i,f i,t i]
  linarith [mul_pos (sub_pos.mpr rl) hd]
end Exchange
#print axioms Exchange.uncertainty
#print axioms Exchange.scaling
#print axioms Exchange.compensate
#print axioms Exchange.strict
#print axioms Exchange.cold
#print axioms Exchange.tracefree
#print axioms Exchange.exchangeable
#print axioms Exchange.elastic
#print axioms Exchange.slope_floor
#print axioms Exchange.log_gap
#print axioms Exchange.compare
