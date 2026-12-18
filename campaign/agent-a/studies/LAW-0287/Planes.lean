import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

namespace Planes
open Finset

-- Sum the incidence equations of a whole layer. Each transverse
-- bond is counted twice, each crossing bond once.
theorem plane_even {ι : Type} (s : Finset ι) (n inc half : ι → ℤ)
    (left right horizontal : ℤ)
    (gauss : ∀ i ∈ s, n i + inc i = 2 * half i)
    (cut : ∑ i ∈ s, inc i = left + right + 2 * horizontal)
    (balance : right - left = 0) :
    ∑ i ∈ s, n i = 2 * ((∑ i ∈ s, half i) - left - horizontal) := by
  have hg := sum_congr (s₁ := s) rfl gauss
  rw [sum_add_distrib, ← mul_sum] at hg
  linarith

theorem immobile (a b u v : ℤ) (h : a = 2*u) (k : b = 2*v) :
    b ≠ a + 1 ∧ b ≠ a - 1 := by omega

theorem square (s t : ℤ) :
    -s + 0 + (-1)*(-s) = 0 ∧ 0 - t + (-1)*(-t) = 0 ∧
    (1:ℤ)+1-1=1 := by constructor <;> [ring; constructor <;> ring]

theorem copy_rival (x y : ℤ) :
    (x+1)+(y-1)=x+y ∧ (x+1)-x=1 := by constructor <;> ring

-- At an outer corner of the shear stencil and at the matching middle corner.
theorem shear (s t u : ℤ) :
    s*t*(-s) + (-s*t)*(-s) = 0 ∧
    s*t*(-t) + (-s*t)*(-t) = 0 ∧
    2*(-s*t)*(-u) + 2*(s*t)*(-u) = 0 ∧
    (-2*s*t)*(-s) + 2*(s*t)*(-s)=0 ∧
    (-2*s*t)*(-t) + 2*(s*t)*(-t)=0 ∧
    4*(s*t)*u + 4*(s*t)*(-u)=0 := by
  repeat' first | constructor | ring

-- Odd signed winding forces odd unsigned crossing count.
theorem abs_parity (p m j : ℤ) (signed : p-m=2*j+1) :
    p+m=2*(j+m)+1 := by omega

theorem reference (a b j k : ℤ) (even : a+b=2*k) (odd : a=2*j+1) :
    b=2*(k-j-1)+1 ∧ b≠0 := by omega

theorem minimal_length {ι : Type} (s : Finset ι) (a b j k : ι → ℤ)
    (ha : ∀ i ∈ s, a i ≥ 0) (hb : ∀ i ∈ s, b i ≥ 0)
    (even : ∀ i ∈ s, a i+b i=2*k i) (odd : ∀ i ∈ s, a i=2*j i+1) :
    2*(s.card : ℤ) ≤ ∑ i ∈ s, (a i+b i) := by
  have h : ∀ i ∈ s, (2:ℤ) ≤ a i+b i := by
    intro i hi
    have := reference _ _ _ _ (even i hi) (odd i hi)
    specialize ha i hi
    specialize hb i hi
    specialize odd i hi
    omega
  have g := sum_le_sum h
  simpa [mul_comm] using g

-- Local symmetric stress has zero first moments: three quadratic
-- virtual displacements give all three pair sums.
theorem no_dipole (x y z : ℝ) (a : x+y=0) (b : y+z=0) (c : z+x=0) :
    x=0 ∧ y=0 ∧ z=0 := by
  constructor <;> [linarith; constructor <;> linarith]

theorem segment_first (r s x y : ℝ) :
    (x+r)*(y+s)-x*y=r*(y+s/2)+s*(x+r/2) := by ring

-- Entrywise [S*,[H,S]] on a transition, for real/imaginary parts.
theorem commutator (x y u v h : ℝ) :
    (y-x)*((-h)*x-y*(-h))+(v-u)*((-h)*u-v*(-h)) =
    h*((y-x)^2+(v-u)^2) := by ring

theorem pole_bound (q c C w en rem : ℝ) (hq : 0<q)
    (hw : 0≤w) (hr : 0≤rem) (he : c*q ≤ en)
    (budget : en*w+rem ≤ C*q^4) : c*w ≤ C*q^3 := by
  apply le_of_mul_le_mul_left _ hq
  have h := mul_le_mul_of_nonneg_right he hw
  nlinarith

theorem metric_excluded (q C z en w rem : ℝ) (hr : 0 ≤ rem)
    (budget : en*w+rem ≤ C*q^4) (residue : z ≤ en*w)
    (small : C*q^4 < z) : False := by linarith

theorem gram (p c a b : ℝ) (hp : 0<p) (hc : 0<c) (nz : a≠0 ∨ b≠0) :
    0 < p*a^2+c*b^2 := by
  rcases nz with h|h <;> positivity

theorem energies (J : ℝ) :
    J/2*(4*6)=12*J ∧ J/2*(4*(12+16+16))=88*J ∧ J/2*6=3*J := by
  constructor <;> [ring; constructor <;> ring]

theorem clock (t h j : ℝ) :
    t/2*(2*h)=t*h ∧ t/2*(2*j)=t*j := by constructor <;> ring

theorem rod (n l : ℝ) : (3*n)*(l/3)=n*l := by ring

-- Coordinates a,b at the start of each segment, bond displacements r,s,
-- and t the third displacement contracted against a quadratic virtual work.
theorem moment_pair {ι : Type} (e : Finset ι) (w a b r s t : ι → ℝ)
    (work : ∑ i ∈ e, w i * t i *
      ((a i+r i)*(b i+s i)-a i*b i) = 0) :
    (∑ i ∈ e, w i*t i*r i*(b i+s i/2)) +
    (∑ i ∈ e, w i*t i*s i*(a i+r i/2)) = 0 := by
  rw [← sum_add_distrib, ← work]
  apply sum_congr rfl
  intro i _
  ring

-- Oriented matrix entries (x,y), weights equal to (H−E)xy ψx ψy.
-- Kernel equation contracted with diagonal O² on either side.
theorem spectral_identity {ι : Type} (e : Finset ι) (W x y : ι → ℝ)
    (l : ∑ i ∈ e, W i*x i^2 = 0) (r : ∑ i ∈ e, W i*y i^2 = 0) :
    2 * (∑ i ∈ e, W i*x i*y i) =
    ∑ i ∈ e, -W i*(x i-y i)^2 := by
  have add : 2 * (∑ i ∈ e, W i*x i*y i) = 2 * (∑ i ∈ e, W i*x i*y i) - (∑ i ∈ e, W i*x i^2) - (∑ i ∈ e, W i*y i^2) := by rw [l,r]; ring
  rw [add, mul_sum, ← sum_sub_distrib, ← sum_sub_distrib]
  apply sum_congr rfl
  intro i _
  ring

theorem spectral_ceiling {ι : Type} (e : Finset ι) (weight delta : ι → ℝ)
    (C q : ℝ) (hw : ∀ i ∈ e, 0 ≤ weight i)
    (hd : ∀ i ∈ e, delta i ^ 2 ≤ C * q ^ 4) :
    (∑ i ∈ e, weight i * delta i ^ 2) ≤ (∑ i ∈ e, weight i)*C*q^4 := by
  rw [mul_assoc, sum_mul]
  exact sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (hd i hi) (hw i hi))

theorem limiting_ratio : (2:ℝ)*8^2=144*(32*(1/6)^2) := by norm_num

theorem relative_cost (zp za base tail : ℝ) (lo : 0 < base)
    (norm : base ≤ za) (t : 0 ≤ tail)
    (diff : 0 < zp-za) (bound : zp-za ≤ 2*base*tail) :
    1 < zp/za ∧ zp/za ≤ 1+2*tail := by
  have ha : 0 < za := by linarith
  constructor
  · rw [lt_div_iff₀ ha]
    linarith
  · rw [div_le_iff₀ ha]
    nlinarith [mul_le_mul_of_nonneg_right norm t]

theorem geometric_tail (n a : ℝ) (hn : 0<n) :
    a*(n+1)/n=a+(a*(n+1)/n)/(n+1) := by
  have hn' : 0 < n+1 := by linarith
  field_simp
  ring

theorem ambiguity (z q : ℝ) (hq : q ≠ 0) :
    (z*q^4)/(q^2)^2=z := by
  field_simp
  left; ring

-- The force values label basis states. Apply to the real and imaginary
-- parts of each interaction independently, including zero entries.
theorem commute {ι : Type} (s : Finset ι) (F v : ι → ℝ) (H : ι → ι → ℝ)
    (pres : ∀ x y, H x y ≠ 0 → F x = F y) (x : ι) :
    F x * (∑ y ∈ s, H x y * v y) =
      ∑ y ∈ s, H x y * (F y * v y) := by
  rw [mul_sum]
  apply sum_congr rfl
  intro y _
  by_cases h : H x y = 0
  · simp [h]
  · rw [pres x y h]; ring

theorem dressed_volume (f l r : ℤ) (hl : l=0) (hr : r=0) :
    f+(l+r)=f ∧ f-(l+r)=f := by simp [hl,hr]

theorem shared_corner (m : ℤ) : (m+1+1)%2=m%2 := by omega

theorem top_degree (n : ℕ) (low : n < 4) (acts : 4 ≤ n) : False := by omega

theorem equal_TT (a q : ℝ) :
    q^2*(a^2+(-a)^2- (a+(-a))^2)=q^2*(2*a^2) := by ring

end Planes
#print axioms Planes.plane_even
#print axioms Planes.immobile
#print axioms Planes.square
#print axioms Planes.copy_rival
#print axioms Planes.shear
#print axioms Planes.abs_parity
#print axioms Planes.reference
#print axioms Planes.minimal_length
#print axioms Planes.no_dipole
#print axioms Planes.segment_first
#print axioms Planes.commutator
#print axioms Planes.pole_bound
#print axioms Planes.metric_excluded
#print axioms Planes.gram
#print axioms Planes.energies
#print axioms Planes.clock
#print axioms Planes.rod
#print axioms Planes.moment_pair
#print axioms Planes.spectral_identity
#print axioms Planes.spectral_ceiling
#print axioms Planes.limiting_ratio
#print axioms Planes.relative_cost
#print axioms Planes.geometric_tail
#print axioms Planes.ambiguity
#print axioms Planes.commute
#print axioms Planes.dressed_volume
#print axioms Planes.shared_corner
#print axioms Planes.top_degree
#print axioms Planes.equal_TT
