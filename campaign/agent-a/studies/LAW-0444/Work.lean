import Mathlib
namespace L444

theorem disjoint {α β : Type} (f : α → α) (g : β → β) (x : α) (y : β) :
    Prod.map f id (Prod.map id g (x,y)) = Prod.map id g (Prod.map f id (x,y)) := rfl
theorem incomparable (a b : ℝ) (ha : 0<a) (hb : 0<b) :
    0<a*b := mul_pos ha hb
theorem velocityPolarization (x y z : ℝ)
    (hx : x=y+z) (hy : y=z+x) (hz : z=x+y) :
    x=0 ∧ y=0 ∧ z=0 := by
  constructor
  · linarith
  · constructor <;> linarith
theorem hess (a b h : ℝ) (hh : h ≠ 0) (he : a*h=h*b) : a=b := by
  have ht : (a-b)*h=0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp ht).resolve_right hh)
theorem resonant (a b k : ℝ) (hn : k ≠ 0)
    (he : (a-b)*k=(b-a)*k) : a=b := by
  have ht : (a-b)*k=0 := by linarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp ht).resolve_right hn)
theorem path (a b c : ℝ) (h : a=b) (j : b=c) : a=c := h.trans j
theorem currentWitness : (1-(16:ℝ)/25)*5-((16:ℝ)/25-1)*5=18/5 := by norm_num
theorem metricMix (x y z : ℝ) :
    ((x+2*y+z)-(x-2*y+z))/4=y := by ring
theorem continuumCurl (a b x y l : ℝ) :
    a*(2*l*x*y)-b*(2*l*x*y)=2*l*(a-b)*x*y := by ring
theorem wedgeFlux (u v r s k : ℝ) :
    (u+k*(u*s-v*r)*s)*r + (v-k*(u*s-v*r)*r)*s = u*r+v*s := by ring
theorem wedgeSpatial (u v r s k : ℝ) :
    -u*(-r-k*(u*s-v*r)*v)-v*(-s+k*(u*s-v*r)*u)=u*r+v*s := by ring
theorem pump (h : ℝ) (hl : 0<h) (hu : h<1) : 0<1-h ∧ 1-h<1 := by
  constructor <;> linarith
theorem scaleFree (x y a : ℝ) (ha : 0<a) (h : x<y) : a*x<a*y :=
  mul_lt_mul_of_pos_left h ha
theorem grain (d L : ℝ) (hd : 0<d) (hL : 0<L) : (8*d/3)*L < (8*d/3)*(2*L) := by
  apply mul_lt_mul_of_pos_left
  · linarith
  · positivity
theorem cut (x b : ℝ) (h : x ≥ 36/100) (hb : |b| ≤ 3/100) :
    x+b-18/100 ≥ 15/100 := by linarith [(abs_le.mp hb).1]
end L444
#print axioms L444.disjoint
#print axioms L444.incomparable
#print axioms L444.velocityPolarization
#print axioms L444.hess
#print axioms L444.resonant
#print axioms L444.path
#print axioms L444.currentWitness
#print axioms L444.metricMix
#print axioms L444.continuumCurl
#print axioms L444.wedgeFlux
#print axioms L444.wedgeSpatial
#print axioms L444.pump
#print axioms L444.scaleFree
#print axioms L444.grain
#print axioms L444.cut
