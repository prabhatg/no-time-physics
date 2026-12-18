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

namespace Cone

theorem frame (F u v w : ℝ) (h : 0 < F) (e : (F*u)^2+(v+w*u)^2=0) :
    u=0 ∧ v=0 := by
  have hu : F*u=0 := by nlinarith [sq_nonneg (v+w*u)]
  have h0 := (mul_eq_zero.mp hu).resolve_left h.ne'
  subst u
  simp at e
  exact ⟨rfl,e⟩

theorem canonical (r w p q u v : ℝ) :
    (p-w*q)*r*((1/r)*u+w*(v+w*u)) +
    (q-w*(p-w*q)*r)*(v+w*u) = p*u+q*v ∨ r=0 := by
  by_cases h : r=0
  · exact Or.inr h
  left
  field_simp
  ring

theorem groupBound (a b E k gap : ℝ)
    (h : (k-a)^2 ≤ b) (hE : b+gap ≤ E^2) :
    (k-a)^2+gap ≤ E^2 := by linarith

theorem shift (j k c p : ℝ) (h : j=k-c) :
    j-p=k-(p+c) := by linarith

theorem firstCross (m a w : ℝ) (h : 0<w)
    (h1 : m-w^2+w*a=0) (h2 : 0 ≤ m-w^2-w*a) : a ≤ 0 := by
  by_contra! ha
  nlinarith [mul_pos h ha]

theorem slope (w a c : ℝ) (hw : 0<w) (ha : a≤0)
    (h : c*(2*w-a) ≤ 2*w) : c≤1 := by
  by_contra! hc
  nlinarith [mul_pos (sub_pos.mpr hc) (show 0<2*w-a by linarith)]

theorem saturation (a b w : ℝ) (ha : a≤0) (hb : 0≤b)
    (hw : 0<w) (h : 2*w-a = 2*w*(1-b)) : a=0 ∧ b=0 := by
  have h0 : b=0 := by
    by_contra h'
    nlinarith [mul_pos hw (lt_of_le_of_ne hb (Ne.symm h'))]
  exact ⟨by rw [h0] at h; linarith,h0⟩

theorem sandwich (u v w : ℝ) (h : u^2 ≤ v*w) (h0 : v=0) : u=0 := by
  rw [h0] at h
  nlinarith

theorem stationary (a : ℝ) (h : 0≤a) (g : 0≤ -a) : a=0 := by linarith

theorem schur (y t : ℝ) (a : y+2≠0) (b : (y-2)*(y-3)-t≠0) :
    t/(y+2)+t*(y-3)/((y-2)*(y-3)-t) =
    t*(2*y*(y-3)-t)/((y+2)*((y-2)*(y-3)-t)) := by
  field_simp
  ring

theorem coefficient (s p q y : ℝ) (h : 12*y= -p) :
    -s*y/2-q/72=s*p/24-q/72 := by linarith [congrArg (fun t : ℝ => s*t) h]

theorem mismatch (p q : ℝ) (h : 0<q) (g : q≤p) :
    q/360 < p/24-q/72 := by linarith

theorem spectral (a b gp gm : ℝ) (ha : 0<a) (hb : 0<b)
    (hg : 0<gp) (h : a*gm=b*gp) : 0<gm := by
  by_contra! h0
  nlinarith [mul_nonpos_of_nonneg_of_nonpos ha.le h0,mul_pos hb hg]

theorem shell (m b q : ℝ) (h : 2*m*q=b) :
    (m-q)^2=m^2-b+q^2 := by linarith

theorem vertex (m b q g : ℝ) (h : 2*m*q=b) :
    g*(m*(m-q)-m^2-q*m) = -g*b := by rw [← h]; ring

theorem width (m b q g f pi : ℝ) (h : 2*m*q=b)
    (hm : 0<m) (hf : 0<f) (hp : 0<pi) :
    2*q*(g*m*q/f)^2/(8*pi*m^2) = g^2*b^3/(32*pi*m^3*f^2) := by
  rw [← h]
  field_simp
  ring

theorem leakage (g b : ℝ) (h : 0<b) :
    b^5*(g^2/b^2)=g^2*b^3 := by field_simp; ring

theorem massBound (x y : ℝ) (hx : 0<x) (h : x*y=1)
    (hm : x+y<24) : 1<24*x := by nlinarith [mul_lt_mul_of_pos_left hm hx]

theorem productBound (x G W H : ℝ) (hx : 1<24*x) (hg : 0<G)
    (h : 8*W*H=G*x) : G/192<W*H := by nlinarith [mul_lt_mul_of_pos_left hx hg]

theorem envelope (k t s c : ℝ) (h : s^2+c^2=1) :
    (k-(t-s))^2+(1-c)^2 =
      k^2+(2*(1-c)-t^2)+2*(s-t)*(k-t) := by linarith

theorem edge (k t s c d : ℝ) (h : s^2+c^2=1)
    (ht : 2*(1-d)-k^2 ≤ 2*(1-c)-t^2+2*(s-t)*(k-t)) :
    2*(1-d) ≤ (k-(t-s))^2+(1-c)^2 := by
  rw [envelope k t s c h]
  linarith

theorem crossing (k a b m n : ℝ) (h : (k-a)^2+m=(k-b)^2+n)
    (hab : a≠b) : 2*k*(b-a)=b^2-a^2+n-m ∧ 2*(k-a)≠2*(k-b) := by
  constructor
  · linarith
  · exact fun e => hab (by linarith)

theorem noClock (f t : ℝ) : (2*f)*(t/2)=f*t := by ring

theorem noRuler (p l : ℝ) : (p/2)*(2*l)=p*l := by ring

theorem secant {ι : Type} (s : Finset ι) (r m : ι → ℝ) (z y : ℝ)
    (hz : ∀ i ∈ s, z < m i) (hy : ∀ i ∈ s, y < m i) :
    (∑ i ∈ s, r i/(m i-y)) - (∑ i ∈ s, r i/(m i-z)) =
      (y-z)*∑ i ∈ s, r i/((m i-y)*(m i-z)) := by
  rw [← Finset.sum_sub_distrib, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  have h1 := sub_pos.mpr (hz i hi)
  have h2 := sub_pos.mpr (hy i hi)
  field_simp
  ring

theorem positiveWeight {ι : Type} (s : Finset ι) (r m : ι → ℝ) (z y : ℝ)
    (hz : ∀ i ∈ s, z < m i) (hy : ∀ i ∈ s, y < m i)
    (hr : ∀ i ∈ s, 0 ≤ r i) (hn : ∃ i ∈ s, 0 < r i) :
    0 < ∑ i ∈ s, r i/((m i-y)*(m i-z)) := by
  apply Finset.sum_pos'
  · intro i hi
    exact div_nonneg (hr i hi) (mul_pos (sub_pos.mpr (hy i hi)) (sub_pos.mpr (hz i hi))).le
  obtain ⟨i, hi, hp⟩ := hn
  exact ⟨i,hi,div_pos hp (mul_pos (sub_pos.mpr (hy i hi)) (sub_pos.mpr (hz i hi)))⟩

theorem slow {ι : Type} (s : Finset ι) (r m : ι → ℝ) (z y : ℝ)
    (hz : ∀ i ∈ s, z < m i) (hy : ∀ i ∈ s, y < m i)
    (hr : ∀ i ∈ s, 0 ≤ r i) (hn : ∃ i ∈ s, 0 < r i) :
    0 < 1/(1+∑ i ∈ s, r i/((m i-y)*(m i-z))) ∧
    1/(1+∑ i ∈ s, r i/((m i-y)*(m i-z))) < 1 := by
  have h := positiveWeight s r m z y hz hy hr hn
  constructor
  · positivity
  · apply (div_lt_iff₀ (by linarith : 0 < 1+∑ i ∈ s, r i/((m i-y)*(m i-z)))).mpr
    linarith

theorem harmonic (f w k : ℝ) (hf : 0<f) : f^2*(k^2-w^2)=0 ↔ k^2=w^2 := by
  rw [mul_eq_zero, or_iff_right (pow_ne_zero 2 hf.ne'), sub_eq_zero]

theorem redshift (p q t : ℝ) (h : 0<1+q) (ht : 0<t) :
    (1+p)*t/((1+q)*t)-1=(p-q)/(1+q) := by
  field_simp
  ring

theorem boost (p q a b t : ℝ) (ha : a≠0) (hb : b≠0) :
    (a*(1+p)*t)/a-(b*(1+q)*t)/b=(p-q)*t := by field_simp; ring

theorem exchange (a b r t : ℝ) (h : a+b≠0) :
    (a*t+r+(b*t-r))/(a+b)=t := by field_simp; ring

theorem lattice (x y z : ℝ) :
    (x+y+z)^2 ≤ 3*(x^2+y^2+z^2) := by
  nlinarith [sq_nonneg (x-y),sq_nonneg (x-z),sq_nonneg (y-z)]

end Cone
#print axioms Cone.frame
#print axioms Cone.canonical
#print axioms Cone.groupBound
#print axioms Cone.shift
#print axioms Cone.firstCross
#print axioms Cone.slope
#print axioms Cone.saturation
#print axioms Cone.sandwich
#print axioms Cone.stationary
#print axioms Cone.schur
#print axioms Cone.coefficient
#print axioms Cone.mismatch
#print axioms Cone.spectral
#print axioms Cone.shell
#print axioms Cone.vertex
#print axioms Cone.width
#print axioms Cone.leakage
#print axioms Cone.massBound
#print axioms Cone.productBound
#print axioms Cone.envelope
#print axioms Cone.edge
#print axioms Cone.crossing
#print axioms Cone.noClock
#print axioms Cone.noRuler
#print axioms Cone.secant
#print axioms Cone.positiveWeight
#print axioms Cone.slow
#print axioms Cone.harmonic
#print axioms Cone.redshift
#print axioms Cone.boost
#print axioms Cone.exchange
#print axioms Cone.lattice
