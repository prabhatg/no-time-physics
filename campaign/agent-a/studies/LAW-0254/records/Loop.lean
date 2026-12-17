import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
namespace Loop
-- The source and detectors can have arbitrary additive field-only and orientation-only phases.
theorem signed (a b c p q u : ℝ) :
 ((a+b+p+u)-(a+b+q-u)-(a+c+p-u)+(a+c+q+u))/4=u := by ring
theorem signedError (a b c d r : ℝ)
    (ha : -r≤a ∧ a≤r) (hb : -r≤b ∧ b≤r)
    (hc : -r≤c ∧ c≤r) (hd : -r≤d ∧ d≤r) :
    -r≤(a-b-c+d)/4 ∧ (a-b-c+d)/4≤r := by
  rcases ha with ⟨h1,h2⟩
  rcases hb with ⟨h3,h4⟩
  rcases hc with ⟨h5,h6⟩
  rcases hd with ⟨h7,h8⟩
  constructor <;> linarith
theorem wraps (a b c d u v w x p : ℝ) :
  ((a+2*p*u)-(b+2*p*v)-(c+2*p*w)+(d+2*p*x))/4 =
  (a-b-c+d)/4+p/2*(u-v-w+x) := by ring
theorem oneBranch (x y p : ℝ) (hx : 0≤x ∧ x<p) (hy : 0≤y ∧ y<p)
    (hw : x=y ∨ x≥y+p ∨ y≥x+p) : x=y := by
  rcases hx with ⟨h1,h2⟩
  rcases hy with ⟨h3,h4⟩
  rcases hw with h | h | h
  · exact h
  · linarith
  · linarith
-- Green area as integral of circulation, independent of center.
theorem center (x y dx dy a b : ℝ) :
   (x-a)*dy-(y-b)*dx = x*dy-y*dx-(a*dy-b*dx) := by ring
theorem cauchyPoint (x y dx dy : ℝ) :
    (x*dy-y*dx)^2+(x*dx+y*dy)^2=(x*x+y*y)*(dx*dx+dy*dy) := by ring
-- Over [0,2π], normalized by 2π. Input bounds are integral Cauchy and periodic Wirtinger.
theorem iso (area pos vel len : ℝ)
    (h : area^2≤pos*vel) (hp : pos≤vel) (hv : vel=len^2) :
    area≤len^2 := by
  have h0 : 0≤vel := by rw [hv]; exact sq_nonneg _
  have h1 := mul_le_mul_of_nonneg_right hp h0
  have ha : area≤vel := by nlinarith
  exact ha.trans_eq hv
theorem speed (d dwell v l : ℝ) (hv : 0≤v) (ht : 0≤dwell)
    (h : l≤v*(d-dwell)) : l≤v*d := by nlinarith [mul_nonneg hv ht]
theorem unequal (a b : ℝ) (ha : a^2≥6.175) (hb : b≤1.145) (h : a≥0) :
    2.17*b < a := by
  have big : 2.4848<a := by nlinarith
  linarith
theorem equalTime (s r k t : ℝ) :
 s*(r+t)=s*(k+(t+r-k)) := by ring
theorem active (b h u r k : ℝ) :
 b*h*u*r^2=b*h*u*k^2+b*h*u*(r^2-k^2) := by ring
-- Stadium with cap radius 4r/5 and side 9πr/40. Area in π units, perimeter in 2π units.
theorem stadium (r : ℝ) :
 (4*r/5)^2+2*(4*r/5)*(9*r/40)=r^2 ∧
 4*r/5+9*r/40=41*r/40 := by constructor <;> ring
theorem affordable (r : ℝ) (hr : r≤2.5) : 0.12-r/40≥0.0575 := by linarith
theorem scaleAlias (a t l k B p r : ℝ) :
 (k*l)^2*B=l^2*(k^2*B) ∧ (a*t)*r=t*(a*r) ∧ (k*l)*p=l*(k*p) := by
 constructor
 · ring
 · constructor <;> ring
#print axioms signed
#print axioms signedError
#print axioms wraps
#print axioms oneBranch
#print axioms center
#print axioms cauchyPoint
#print axioms iso
#print axioms speed
#print axioms unequal
#print axioms equalTime
#print axioms active
#print axioms stadium
#print axioms affordable
#print axioms scaleAlias
end Loop
