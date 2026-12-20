import Mathlib
noncomputable section
namespace W364

def C (s w v ξ : ℝ) := s*(1-6*ξ)+w-4*v
theorem conformal (s w v : ℝ) : C s w v (1/6)=w-4*v := by unfold C;ring
theorem generation (n : ℝ) : C 4 (16*n) 12 (1/6)=16*n-48 := by unfold C;ring
theorem onlyThree (n : ℕ) : C 4 (16*n) 12 (1/6)=0 ↔ n=3 := by
 rw [generation]
 constructor
 · intro h
   have t : (n:ℝ)=3 := by linarith
   exact_mod_cast t
 · intro h; rw [h]; norm_num
theorem noFifteen (n : ℤ) : 15*n≠48 := by omega
theorem noshift (n : ℤ) : 16*n+4≠48 ∧ 16*n-8≠48 := by omega
theorem newVector (w v : ℤ) : 0 ≤ 48+w-4*(12+v) ↔ 4*v≤w := by omega
theorem layer (n : ℝ) : C 4 (45+n) 12 (1/2)=n-11 := by unfold C;ring
theorem scalar (s w v : ℝ) : C s w v 0=s+w-4*v := by unfold C;ring
theorem susy : C 98 61 12 (1/6)=13 ∧ C 98 61 12 (1/2)= -183 := by
 norm_num [C]
theorem trace (s w v : ℝ) : s+2*v-2*w=(s-6*v)-2*(w-4*v) := by ring
theorem zeroBoth (s w v : ℤ) (h : w=4*v) : s+2*v-2*w=0 ↔ s=6*v := by omega
theorem scalarVolume : 4+2*12-2*(48:ℤ)= -68 := by norm_num
theorem gravitino : 4-2-(1:ℤ)=1 := by norm_num
theorem shared (x : ℝ) : 48*x-4*12*x=0 := by ring
theorem split (x y : ℝ) : 48*x-4*12*y>0 ↔ x>y := by constructor <;> intro h <;> linarith
theorem sign (x y : ℝ) (hx : x≤9.516) (hy : 10.787≤y) : 48*x-48*y< -61 := by linarith
theorem need (x y : ℝ) (a : 9.513≤x) (b : x≤9.516)
 (c : 10.787≤y) (d : y≤10.790) : 54*x-48*y<0 ∧ 0<55*x-48*y := by
 constructor <;> linarith
theorem signPrior (x y : ℝ) (a : 9.513≤x) (b : x≤9.516)
 (c : 10.787≤y) (d : y≤10.790) : 52*x<52*y ∧ 52*y<65*x := by constructor <;> linarith
theorem allExtra (x y : ℝ) (hx : x≤9.516) (hy : 9.64≤y) : x<y := by linarith
theorem scale (b v : ℝ) (hb : b ≠ 0) :
 v/b^2=16*Real.pi^2 ↔ v=16*Real.pi^2*b^2 := div_eq_iff (pow_ne_zero _ hb)

theorem midpoint (x y : ℝ) (hx : 0<x) (hy : 0<y) :
 (1/x+1/y)/2-2/(x+y)=(x-y)^2/(2*x*y*(x+y)) := by
 field_simp
 ring
theorem quadratic (x y : ℝ) (hx : 0<x) (hy : 0<y) :
 (1/x^2+1/y^2)/2-4/(x+y)^2=
 ((1/x+1/y)/2-2/(x+y))*(1/x+1/y+2/(x+y)) := by
 field_simp
 ring
theorem locked (x y : ℝ) (hx : 0<x) (hy : 0<y)
 (h : (1/x^2+1/y^2)/2=4/(x+y)^2) : x=y := by
 have z := quadratic x y hx hy
 rw [h,sub_self,midpoint x y hx hy] at z
 by_contra ne
 have k : 0 < (x-y)^2 := sq_pos_of_ne_zero (sub_ne_zero.mpr ne)
 have hp : 0 < (x-y)^2/(2*x*y*(x+y))*(1/x+1/y+2/(x+y)) := by positivity
 linarith
theorem weighted {ι : Type} [Fintype ι] (w g : ι → ℝ) (hw : ∀ i,0<w i)
 (hg : ∀ i,0≤g i) (h : ∑ i,w i*g i=0) (i : ι) : g i=0 := by
 have hi := (Finset.sum_eq_zero_iff_of_nonneg
   (s := Finset.univ) (f := fun j => w j*g j)
   (fun j _ => mul_nonneg (hw j).le (hg j))).mp h i (Finset.mem_univ i)
 exact (mul_eq_zero.mp hi).resolve_left (hw i).ne'
theorem sameSlope (b d μ : ℝ) (p : 0<μ) (h : b*μ=d*μ) : b=d :=
 mul_right_cancel₀ p.ne' h
theorem signLoss (a b : ℝ) : (1-a)^2-(1-b)=b-2*a+a^2 := by ring
theorem soft (a b : ℝ) (ha : 0<a) (h : a<1) (hb : b<a) :
 (1-a)^2<1-b := by nlinarith
theorem hard (a b : ℝ) (ha : 0<a) (h : 2*a<b) : 1-b<(1-a)^2 := by nlinarith
theorem nearBound (m r : ℝ) (hr : 0<r) (h : m*r≤1) :
 m≤1/r := by rwa [le_div_iff₀ hr]

theorem patch (A B R f : ℝ) :
 (A+R/2*B)-f=(A+R/6*B-f)+R/3*B := by ring
theorem radiation (c r d : ℝ) (hr : r=0) (hd : d≠0) : d+c*r≠0 := by simpa [hr] using hd
theorem pole (x : ℂ) (h : x≠0) : x⁻¹≠0 := inv_ne_zero h
theorem measure : (48:ℝ)*(7/8)-48= -6 ∧ (48:ℝ)*(7/8)-36=6 := by norm_num
theorem gauge (x y : ℝ) : (x-y)+y=x := by ring
theorem hidden (x p : ℝ) (h : p>0) : x+p≠x := by linarith
theorem phase (r c s : ℝ) (h : c^2+s^2=1) :
 1+r^2-2*r*c=(r-c)^2+s^2 := by linarith
theorem cal (a b c d : ℝ) (hc : c≠0) : (a*c)*(b*c)/(d*c^2)=a*b/d := by
 by_cases h : d=0
 · simp [h]
 · field_simp
   ring
theorem dwell (x y t : ℝ) : 2*x=2*y+t ↔ x=y+t/2 := by constructor <;> intro h <;> linarith
theorem change (x y t : ℝ) (h : t ≠ 0) : (x*t^4)*(y/t^4)=x*y := by field_simp;ring

theorem primitive (a b u : ℝ) (hd : a+(b-a)*u ≠ 0) :
 let d := a+(b-a)*u
 let w := b*u/d
 (6*w-6*w^2)*((b*d-b*u*(b-a))/d^2) = 6*u*(1-u)*a^2*b^2/d^4 := by
 dsimp
 field_simp
 ring
theorem ends (a b : ℝ) (hb : b ≠ 0) :
 let w := fun u : ℝ => b*u/(a+(b-a)*u)
 let F := fun u : ℝ => 3*(w u)^2-2*(w u)^3
 F 1 - F 0 = 1 := by
 dsimp
 norm_num [hb]
theorem jet (a p q : ℝ) :
 a^2*(p^2+a*q)-(2*a^3*q+6*a^2*p^2)*(3/10) =
 2/5*a^2*(a*q-2*p^2) := by ring
theorem affine (a p q : ℝ) (ha : 0<a)
 (h : (2:ℝ)/5*a^2*(a*q-2*p^2)=0) :
 (2*p^2-a*q)/a^3=0 := by
 have t : 2/5*a^2 ≠ (0:ℝ) := by positivity
 have j := (mul_eq_zero.mp h).resolve_left t
 rw [show 2*p^2-a*q=0 by linarith, zero_div]
theorem sharpen (x y : ℝ) (hx : 0<x) (hy : 0<y) :
 2*((1/x+1/y)/2-2/(x+y))^2 ≤ (1/x^2+1/y^2)/2-4/(x+y)^2 := by
 rw [quadratic x y hx hy]
 have h : 0 ≤ (1/x+1/y)/2-2/(x+y) := by
   rw [midpoint x y hx hy]
   positivity
 have p : 0 ≤ 2/(x+y) := by positivity
 rw [sq, ← mul_assoc, mul_comm (2:ℝ), mul_assoc]
 apply mul_le_mul_of_nonneg_left _ h
 linarith
theorem coupling (L R f ξ : ℝ) :
 (L-R*f/2)-(1-2*ξ)*(-R/2)*f=L-ξ*R*f := by ring
theorem mix (L R f a b : ℝ) (h : a+b=1) :
 a*(L-R*f/2)+b*(L-R*f/2)=L-R*f/2 := by rw [← add_mul,h,one_mul]
theorem tri (k : ℤ) : -1-2*k ≠ 0 := by omega
theorem neutral (a b c : ℝ) : a*(c-b)+a*(b-c)=0 := by ring
theorem ratio (m f g : ℝ) (hf : f≠0) (hg : g≠0) :
 (m / f)/(g/f)=m/g := by field_simp
theorem massScale (m l t : ℝ) :
 m*(l*t)=m*l ↔ m*l=0 ∨ t=1 := by
 rw [← mul_assoc]
 constructor
 · intro he
   have v : m*l*(t-1)=0 := by linarith
   simpa [sub_eq_zero] using mul_eq_zero.mp v
 · rintro (e|e) <;> simp [e]

end W364
#print axioms W364.conformal
#print axioms W364.generation
#print axioms W364.onlyThree
#print axioms W364.noFifteen
#print axioms W364.noshift
#print axioms W364.newVector
#print axioms W364.layer
#print axioms W364.scalar
#print axioms W364.susy
#print axioms W364.trace
#print axioms W364.zeroBoth
#print axioms W364.scalarVolume
#print axioms W364.gravitino
#print axioms W364.shared
#print axioms W364.split
#print axioms W364.sign
#print axioms W364.need
#print axioms W364.signPrior
#print axioms W364.allExtra
#print axioms W364.scale
#print axioms W364.midpoint
#print axioms W364.quadratic
#print axioms W364.locked
#print axioms W364.weighted
#print axioms W364.sameSlope
#print axioms W364.signLoss
#print axioms W364.soft
#print axioms W364.hard
#print axioms W364.nearBound
#print axioms W364.patch
#print axioms W364.radiation
#print axioms W364.pole
#print axioms W364.measure
#print axioms W364.gauge
#print axioms W364.hidden
#print axioms W364.phase
#print axioms W364.cal
#print axioms W364.dwell
#print axioms W364.change
#print axioms W364.primitive
#print axioms W364.ends
#print axioms W364.jet
#print axioms W364.affine
#print axioms W364.sharpen
#print axioms W364.coupling
#print axioms W364.mix
#print axioms W364.tri
#print axioms W364.neutral
#print axioms W364.ratio
#print axioms W364.massScale
