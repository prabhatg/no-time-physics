import Mathlib.Tactic.FieldSimp
import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Positivity
namespace Copies
-- C is the shared past. The relation is reflexive, and C is a downset.
variable {α ι : Type}
def Lift (R : α → α → Prop) (C : α → Prop) (x y : α × ι) : Prop :=
  R x.1 y.1 ∧ (C x.1 ∨ x.2 = y.2)
theorem liftTrans (R : α → α → Prop) (C : α → Prop)
    (t : ∀ a b c, R a b → R b c → R a c)
    (down : ∀ a b, R a b → C b → C a) (x y z : α × ι)
    (h : Lift R C x y) (k : Lift R C y z) : Lift R C x z := by
  refine ⟨t _ _ _ h.1 k.1, ?_⟩
  rcases h.2 with a|a
  · exact Or.inl a
  rcases k.2 with b|b
  · exact Or.inl (down _ _ h.1 b)
  · exact Or.inr (a.trans b)
theorem pastClosed (R : α → α → Prop) (C : α → Prop) (x y : α × ι)
    (i : ι) (down : ∀ a b, R a b → C b → C a)
    (e : Lift R C x y) (h : C y.1 ∨ y.2 = i) : C x.1 ∨ x.2 = i := by
  rcases h with a|a
  · exact Or.inl (down _ _ e.1 a)
  · exact e.2.imp_right (fun h => h.trans a)
theorem distinct (R : α → α → Prop) (C : α → Prop) (x y : α × ι)
    (hx : ¬ C x.1) (h : x.2 ≠ y.2) : ¬ Lift R C x y :=
  fun e => h (e.2.resolve_left hx)
-- Scalar quadratic forms evaluated at arbitrary test vectors.
theorem contrast (a c : ℝ) (h : 0 ≤ a+a-c-c) : 0 ≤ a-c := by linarith
theorem average (n a c : ℝ) (h : 0<n) :
    (n*a+n*(n-1)*c)/n^2=c+(a-c)/n := by field_simp; ring
theorem limitPSD (p s : ℝ) (h : ∀ n : ℕ, 0 < n → 0 ≤ (n:ℝ)*s+p) :
    0 ≤ s := by
  by_contra! neg
  obtain ⟨n,hn⟩ := exists_nat_gt (max 0 (p/(-s)))
  have pos : (0:ℝ) < n := lt_of_le_of_lt (le_max_left _ _) hn
  have q : p/(-s) < n := lt_of_le_of_lt (le_max_right _ _) hn
  have pq := (div_lt_iff₀ (by linarith : 0 < -s)).mp q
  have k := h n (by exact_mod_cast pos)
  linarith
theorem split (n v p : ℝ) (h : 0<n) (a : 2≤p) (b : 1≤n)
    (c : 0≤n*(v-p)+p) : 2*(1-1/n)≤v := by
  have z := mul_nonneg (sub_nonneg.mpr b) (sub_nonneg.mpr a)
  apply (mul_le_mul_left h).mp
  have u : n*(2*(1-1/n))=2*(n-1) := by field_simp
  rw [u]; nlinarith
theorem deficit (n e v : ℝ)
    (b : v=2*(1-(1-e)/n)) : v-2*(1-1/n)=2*e/n := by
  rw [b]; ring
theorem uncertainty (x y : ℝ) (h : 0≤x) (k : 0≤y) (u : 1≤4*x*y) :
    1≤x+y := by nlinarith [sq_nonneg (x-y)]
theorem chshPoint (a b c d : ℝ) (ha : -1≤a ∧ a≤1) (hb : -1≤b ∧ b≤1)
    (hc : c=1 ∨ c= -1) (hd : d=1 ∨ d= -1) :
    a*(c+d)+b*(c-d)≤2 := by
  rcases hc with rfl|rfl <;> rcases hd with rfl|rfl <;> linarith
theorem chshRobust (x y z w a b c d e : ℝ) (h : a+b+c-d≤2)
    (i : x-a≤2*e) (j : y-b≤2*e) (k : z-c≤2*e) (l : d-w≤2*e) :
    x+y+z-w≤2+8*e := by linarith
theorem star (a b m k : ℝ) (hm : 0<m) (h : (m*k)^2≤4*(m*a)*b) :
    m*k^2≤4*a*b := by
  apply (mul_le_mul_left hm).mp; nlinarith
theorem spectators (a b m k : ℝ)
    (h : ∀ n : ℕ, 0 < n → m*k^2*n ≤ 4*a*b*(m+n)) :
    m*k^2 ≤ 4*a*b := by
  apply sub_nonneg.mp
  apply limitPSD (4*a*b*m)
  intro n p
  linarith [h n p]
theorem factor (d x : ℝ) (h : 0<d) :
    4*d*(d+x/(4*d))=4*d^2+x := by field_simp; ring
theorem tips (m a : ℝ) (h : a^2=1+2*m) (p : 0<a) :
    (a/2)*(1/(2*a))=1/4 ∧ (a-1)*(a+1)=2*m := by
  constructor
  · field_simp; ring
  · nlinarith
theorem gram (x y z w : ℝ) :
    (x^2+y^2)*(z^2+w^2)-(x*z+y*w)^2=(x*w-y*z)^2 := by ring
theorem labelGain (k a b : ℝ) (g : k*a^2=1) (z : k*b^2=1) :
    k^2*(a*b)^2=1 := by nlinarith [congrArg (fun t : ℝ => t*(k*b^2)) g]
theorem volume (x y : ℝ) : y*(x-y)=x*y-y^2 := by ring
theorem rays (a g s e : ℝ) : -2*(-(4*g*(s^2+e^2))*a)=8*g*(s^2+e^2)*a := by ring
theorem blind (k x y p : ℝ) (hx : x=p) (hy : y=p) (h : 0<k) :
    ¬ (x=0 ∧ y=k) := by rintro ⟨a,b⟩; linarith
theorem mixed (s e r : ℝ) (q : 0<e) (h : s^2+r*e^2=s^2+e^2) :
    r=1 := by
  have w : (r-1)*e^2=0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp w).resolve_right (by positivity))
theorem density (l t r : ℝ) (p : 0<l) : (r/l^4)*(l*t)^4=r*t^4 := by
  field_simp; ring
end Copies
#print axioms Copies.liftTrans
#print axioms Copies.pastClosed
#print axioms Copies.distinct
#print axioms Copies.contrast
#print axioms Copies.average
#print axioms Copies.limitPSD
#print axioms Copies.split
#print axioms Copies.deficit
#print axioms Copies.uncertainty
#print axioms Copies.chshPoint
#print axioms Copies.chshRobust
#print axioms Copies.star
#print axioms Copies.spectators
#print axioms Copies.factor
#print axioms Copies.tips
#print axioms Copies.gram
#print axioms Copies.labelGain
#print axioms Copies.volume
#print axioms Copies.rays
#print axioms Copies.blind
#print axioms Copies.mixed
#print axioms Copies.density
namespace Matching
theorem subtract (f pole low tail contact : ℝ)
    (h : f=pole+low+tail+contact) : f-pole-low=tail+contact := by linarith
theorem floating (slope high contact : ℝ) (p : 0<slope)
    (h : high≤0) : slope+0*contact≠high := by linarith
theorem signTail (x y m : ℝ) (p : 0<x) (q : x<y) (s : 0≤m) :
    1/(m+y)<1/(m+x) := by
  have t := p.trans q
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]; linarith
theorem noFlat (R x y : ℝ) (p : R=0) :
    x*R=y*R := by rw [p]; ring
theorem siteLeak (p : ℝ) (h : p^2=p+1) : p/(p^2+1)≠0 := by
  have pn : p≠0 := by intro e; rw [e] at h; norm_num at h
  exact div_ne_zero pn (by positivity)
theorem twoTerms (t u v : ℝ) (h : t=u+v) (q : 0<u) (p : 0<v) :
    t≠0 := by linarith
theorem species (n a : ℝ) (h : 0<a) :
    4*n*a=1 ↔ n=1/(4*a) := by
  rw [eq_div_iff (by positivity)]; constructor <;> intro w <;> linarith
theorem pairSlope : (-2:ℝ)*(1/7+10/21)+4*(3/10) = -4/105 := by norm_num
end Matching
#print axioms Matching.subtract
#print axioms Matching.floating
#print axioms Matching.signTail
#print axioms Matching.noFlat
#print axioms Matching.siteLeak
#print axioms Matching.twoTerms
#print axioms Matching.species
#print axioms Matching.pairSlope
