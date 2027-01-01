import Mathlib
namespace L513
open Finset

theorem interval (a b : ℝ) : (a+b)^2-(a-b)^2=4*a*b := by ring

theorem boost (a b r : ℝ) (h : r ≠ 0) :
    (r*a+b/r)^2-(r*a-b/r)^2=4*a*b := by
  rw [interval]
  field_simp <;> ring

theorem diamond (a b c d : ℝ) :
    (a+c)*(b+d)-(a*b+c*d)=a*d+c*b := by ring

theorem reverseTriangle (a b c d : ℝ) :
    (a*d+c*b)^2-4*(a*b)*(c*d)=(a*d-b*c)^2 := by ring

theorem turns (a b : ℝ) (h : a^2+b^2=1) (x y : ℝ) :
    (a*x-b*y)^2+(b*x+a*y)^2=x^2+y^2 := by
  linear_combination (x^2+y^2)*h

theorem cone (u v : ℝ) : (u+v)^2-(u-v)^2=4*u*v := by ring

theorem inertia (a b d : ℝ) (ha : a ≠ 0) (hb : b ≠ 0)
    (h : b*d=a) : (b/a)*d=1 := by field_simp; nlinarith

theorem calibration (x y z : ℝ) : (x+z)-(y+z)=x-y := by ring

theorem common (a b x y : ℝ) :
    (a+x)-(b+y)=a-b+(x-y) := by ring

theorem twoRungs (a b c : ℝ) : (a-b)+(b-c)=a-c := by ring

theorem network {n : ℕ} (w a b : Fin n → ℝ) (q : ℝ)
    (hw : ∑ i, w i=1) (hp : ∀ i, a i-b i=q) :
    ∑ i, w i*(a i-b i)=q := by
  simp_rw [hp]
  rw [← Finset.sum_mul, hw, one_mul]

theorem sign (a b c : ℝ) (h : c ≤ b) (k : b ≤ a) : c-a ≤ 0 := by linarith

theorem squareGain (x y g : ℝ) (hy : 0<y) (h : g*y=x) :
    g=x/y := (eq_div_iff hy.ne').mpr h

theorem dust (b m : ℝ) (h : m=6*b) : m-b=5*b := by linarith

theorem hubble (b m h : ℝ) (hm : 0 < m) (z : h^2*m=6*b) :
    (100*h)^2=60000*b/m := by
  rw [eq_div_iff hm.ne']
  linarith

theorem mismatch (b c : ℝ) (h : b=0.02237) (k : c=0.1200) :
    c-5*b=0.00815 := by linarith

theorem sbf (g v : ℝ) (h : g=1+v) (hv : 0<v) : g>1 := by linarith

theorem gainTangent (u : ℝ) :
    3/2*u^2-(21/50*u^2-3/50*u^3)*(3+u) =
      3/50*u^2*(u-2)^2 := by ring

theorem gainLower (u f : ℝ) (hp : -1<u) (h : 3/2*u^2 ≤ f*(3+u)) :
    21/50*u^2-3/50*u^3 ≤ f := by
  apply le_of_mul_le_mul_right _ (show 0 < 3+u by linarith)
  have t : 0 ≤ 3/50*u^2*(u-2)^2 := by positivity
  linarith only [h,t,gainTangent u]

theorem young (u y : ℝ) : u*y ≤ 3/10*u^2+5/6*y^2 := by
  nlinarith only [sq_nonneg (3*u-5*y)]

theorem point (u y f : ℝ) (hp : -1<u) (h : 3/2*u^2 ≤ f*(3+u)) :
    u*y-f ≤ 5/6*y^2 + 3/50*(u^3-2*u^2) := by
  linarith only [gainLower u f hp h, young u y]

-- u=G-1, y=centered log G, f=G log G-G+1.
-- Assume the scalar entropy bound and third moment condition.
theorem scatter {n : ℕ} (w u y f : Fin n → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hp : ∀ i, -1<u i)
    (hc : ∀ i, 3/2*(u i)^2 ≤ f i*(3+u i))
    (hm : ∑ i, w i*((u i)^3-2*(u i)^2) ≤ 0) :
    ∑ i, w i*(u i*y i-f i) ≤ 5/6*∑ i, w i*(y i)^2 := by
  have t : ∑ i, w i*(u i*y i-f i) ≤
      ∑ i, (5/6*(w i*(y i)^2)+3/50*(w i*((u i)^3-2*(u i)^2))) := by
    apply Finset.sum_le_sum
    intro i _
    have h := mul_le_mul_of_nonneg_left (point (u i) (y i) (f i) (hp i) (hc i)) (hw i)
    linarith only [h]
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum] at t
  linarith only [t,hm]

theorem weight (x : ℝ) (h : x≤1) : 2*x^3≤2*x^2 := by
  nlinarith only [mul_nonneg (sq_nonneg x) (sub_nonneg.mpr h)]

theorem split (a b v : ℝ) (ha : a≤5/6*v) (hb : 0≤b) :
    (a-b)/2 ≤ 5/12*v := by linarith

theorem direction (a b : ℝ) (h : a≤b) : (a-b)/2≤0 := by linarith

theorem host (x y z : ℝ) : (x+z)-(y+z)=x-y := by ring

theorem twoBins (p r : ℝ) (hp : 0<p) :
    (1-p)*r+p*((1-(1-p)*r)/p)=1 := by field_simp <;> ring

theorem lattice (x y : ℝ) (a : x≠0) (b : y≠0) :
    x/y*(y/x)=1 := by field_simp

end L513
#print axioms L513.interval
#print axioms L513.boost
#print axioms L513.diamond
#print axioms L513.reverseTriangle
#print axioms L513.turns
#print axioms L513.cone
#print axioms L513.inertia
#print axioms L513.calibration
#print axioms L513.common
#print axioms L513.twoRungs
#print axioms L513.network
#print axioms L513.sign
#print axioms L513.squareGain
#print axioms L513.dust
#print axioms L513.hubble
#print axioms L513.mismatch
#print axioms L513.sbf
#print axioms L513.gainTangent
#print axioms L513.gainLower
#print axioms L513.young
#print axioms L513.point
#print axioms L513.scatter
#print axioms L513.weight
#print axioms L513.split
#print axioms L513.direction
#print axioms L513.host
#print axioms L513.twoBins
#print axioms L513.lattice
