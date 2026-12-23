import Mathlib
namespace L442

theorem curvatureDot (a l u v : ℝ) :
    2*a*((u-l*v)-(v-3*l*v)) = 2*a*u+2*a*(2*l-1)*v := by ring
theorem traceChoice (a l : ℝ) (ha : 0<a) (h : 2*a*(2*l-1)=0) : l=1/2 := by
  have hx : 2*a ≠ 0 := by positivity
  have := (mul_eq_zero.mp h).resolve_left hx
  linarith
theorem species (d e g a : ℝ) (hd : g-d=0) (he : e-2*a*d=0) :
    d=g ∧ e=2*a*g := by
  have : g=d := by linarith
  rw [this]
  exact ⟨rfl, by linarith⟩
theorem edge (x y u : ℝ) (hu : u ≠ 0) (h : x*u+y*(-u)=0) : x=y := by
  have h1 : (x-y)*u=0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h1).resolve_right hu)
theorem connected (x y z : ℝ) (a : x=y) (b : y=z) : x=z := a.trans b
theorem speedRival : (1:ℝ)*4 ≠ 1 := by norm_num
theorem response (x y u : ℝ) :
    x^2+y^2+2*u^2-(x+y)^2/2=((x-y)^2+4*u^2)/2 := by ring
theorem residue (a : ℝ) (h : 2-4*a=0) : a=1/2 := by linarith
theorem wrongSign (u : ℝ) (h : 0<u) : (-u-u)<0 := by linarith
theorem factor (s x y : ℝ) :
    (s-x^2)*(s-y^2)=s^2-s*(x^2+y^2)+x^2*y^2 := by ring
theorem screen (x y t : ℝ) :
    x^2+y^2+2*t^2-(x+y)^2/2 = (x-y)^2/2+2*t^2 := by ring
theorem curlWork (u q r : ℝ) (hr : r ≠ 0) :
    q*(u-r*q)/r=q*u/r-q^2 := by
  field_simp
  ring
theorem positiveImpedance (x y a : ℝ) (hx : 0<x) (ha : 0<a) :
    0 < (x+a)/(a*((x+a)^2+y^2)) := by positivity
theorem vectorRatio (u : ℝ) : 4*(u/2)^2=u^2 := by ring
theorem timing (k t w : ℝ) : k*t+w*t=(k+w)*t := by ring
theorem disk (q x y u v : ℝ) (hq : q≠0) :
    x*u+y*v-q*(u^2+v^2)/2 =
    (x^2+y^2)/(2*q)-q*((u-x/q)^2+(v-y/q)^2)/2 := by
  field_simp
  ring
theorem odds (a b : ℝ) (hb : 0<b) : a/b>100 ↔ a>100*b :=
  lt_div_iff₀ hb
theorem cut (m b : ℝ) (hm : m ≥ 3/10) (hb : |b| ≤ 1/20) :
    1/4 ≤ m+b := by linarith [(abs_le.mp hb).1]
end L442
#print axioms L442.curvatureDot
#print axioms L442.traceChoice
#print axioms L442.species
#print axioms L442.edge
#print axioms L442.connected
#print axioms L442.speedRival
#print axioms L442.response
#print axioms L442.residue
#print axioms L442.wrongSign
#print axioms L442.factor
#print axioms L442.screen
#print axioms L442.curlWork
#print axioms L442.positiveImpedance
#print axioms L442.vectorRatio
#print axioms L442.timing
#print axioms L442.disk
#print axioms L442.odds
#print axioms L442.cut
