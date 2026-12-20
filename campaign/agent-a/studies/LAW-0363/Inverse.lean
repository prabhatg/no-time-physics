import Mathlib
noncomputable section
namespace W363

def rad (a b : ℝ) := (a*b)^2+4/5*a*b*(a-b)^2+(a-b)^4/7
theorem moment (a b : ℝ) :
 ((a+b)/2)^4+3/10*((a+b)/2)^2*(a-b)^2+3/560*(a-b)^4=rad a b := by
 unfold rad
 ring

theorem radPos (a b : ℝ) (ha : 0 < a) (hb : 0 < b) (hne : a ≠ b) :
 (a*b)^2 < rad a b := by
 unfold rad
 have hd : 0 < (a-b)^2 := sq_pos_of_ne_zero (sub_ne_zero.mpr hne)
 have he : 0 < 4/5*a*b*(a-b)^2 := by positivity
 linarith [show 0 ≤ (a-b)^4/7 by positivity]

theorem atten (a b h : ℝ) (ha : 0<a) (hb : 0<b) (hne : a≠b)
 (hr : h^2*rad a b=(a*b)^2) : h^2<1 := by
 have hh := radPos a b ha hb hne
 have hp : 0<rad a b := lt_of_le_of_lt (sq_nonneg _) hh
 apply lt_of_mul_lt_mul_right _ hp.le
 rw [hr,one_mul]
 exact hh

theorem case12 (h : ℝ) (hr : h^2*rad 1 2=(1*2)^2) : 201*h^2=140 := by
 unfold rad at hr
 linarith

theorem closure (x y z : ℝ) (hy : y≠0) (hz : z≠0) : (x/y)*(y/z)=x/z := by
 field_simp

theorem exitGap (A B C : ℝ) (h : C^2*9117360=7710973*(A*B)^2)
 (hp : 0<A*B) : C≠A*B := by
 intro e
 rw [e] at h
 linarith [sq_pos_of_pos hp]

theorem linearNull (a b u : ℝ) :
 ((1-u)*a+u*b)^2-a*b = (a*(1-u)^2-b*u^2)*(a-b) := by ring

theorem density (v rho c : ℝ) (hc : c ≠ 0) :
 (v*c^4)*(rho/c^4)=v*rho := by field_simp; ring

theorem gauge (x y z g : ℝ) : (x+g-y)+(y-g-z)=x-z := by ring
theorem curvature (a b : ℝ) (ha : a≠0) :
 a^2*(6*b/a^3)/3=2*b/a := by field_simp; ring
theorem ricci (u v a : ℝ) :
 (u+v/2*a)-(u+v/6*a)=v/3*a := by ring

theorem radiation (r x y ξ : ℝ) (h : r=0) (d : x≠y) : x+ξ*r ≠ y := by
 simpa [h] using d

theorem wave (H H' H'' S S' k : ℝ) :
 H''*S+2*H'*S'+H*(-k^2*S)+k^2*(H*S) = H''*S+2*H'*S' := by ring

theorem ray (A B S : ℝ) : (A+B)*S-A*S=B*S := by ring

theorem weighted (H G T : ℝ) (hp : H ≠ 0) : (H*G)/H+T=G+T := by field_simp

theorem repair (D P V f y : ℝ) (hi : D*P=1) (h : y=P*(f-V*y)) :
 (D+V)*y=f := by
 have h1 : D*y=D*(P*(f-V*y)) := congrArg (fun z => D*z) h
 rw [← mul_assoc,hi,one_mul] at h1
 linarith

theorem matrixRepair {ι : Type} [Fintype ι] [DecidableEq ι]
 (D P V Q : Matrix ι ι ℝ) (hi : D*P=1) (h : Q=P-P*V*Q) :
 (D+V)*Q=1 := by
 have h1 : D*Q=D*(P-P*V*Q) := congrArg (fun z => D*z) h
 rw [Matrix.mul_sub, ← Matrix.mul_assoc, ← Matrix.mul_assoc,hi,one_mul] at h1
 rw [Matrix.add_mul,h1,sub_add_cancel]

theorem diagonal (x p : ℝ) (h : p=0) : x*p≠1 := by simp [h]
theorem calibration (x y c : ℝ) : x*y+c=x*y ↔ c=0 := by constructor <;> intro h <;> linarith

theorem thinned (n : ℝ) :
 (1-9*n+16*n^2/2-8*n^3/6)=1-9*n+8*n^2-4*n^3/3 := by ring

theorem finite (r x y z : ℝ) :
 (z+r*y)-(z+2*r*x)-r*(y+r*x)+(r^2+2*r)*(x+r)=r^2*(r+2) := by ring

theorem lower (r x y z t : ℝ) (hr : 0<r)
 (h0 : x+r≤t) (h1 : -(y+r*x)≤t) (hc : z+r*y≤t) (hd : -(z+2*r*x)≤t) :
 r^2/(r+1)≤t := by
 rw [div_le_iff₀ (by linarith : 0<r+1)]
 apply le_of_mul_le_mul_right _ (by linarith : 0<r+2)
 linarith [mul_le_mul_of_nonneg_left h0 (show 0≤r^2+2*r by positivity),
    mul_le_mul_of_nonneg_left h1 hr.le]

theorem obstruction (x : ℝ) (h : 0<x)
 (a : 38*x^6*(285*x^2-140*x-7)=0) (b : 7*x^5*(12*x-5)=0) : False := by
 have hp : 0<7*x^5 := by positivity
 have hl := (mul_eq_zero.mp b).resolve_left hp.ne'
 have hx : x=5/12 := by linarith
 rw [hx] at a
 norm_num at a

theorem cavity (x b : ℝ) : (4*(x+b)-(4*x+b))/3=b := by ring
theorem third (p w b : ℝ) (a : p+w=b) (d : 4*p+16*w=b) :
 9*p+81*w= -9*b := by linarith

theorem mediator (m : ℝ) (h : m≠0) : m^2/(m^2+m^2)=1/2 := by
 field_simp
 ring

theorem coneCounts (T v : ℝ) (hv : v ≠ 0) : (v*T^4)/v=T^4 := by field_simp
theorem radar (out back delay : ℝ) : (out+delay+back-delay)/2=(out+back)/2 := by ring
theorem scale (x r w : ℝ) (hr : r≠0) : (r*x)*(w/r)=x*w := by field_simp; ring

theorem covariance (a b c : ℝ) : (a*b+c)-a*b=c := by ring
theorem positivity (x y : ℝ) : 0≤x^2+y^2 := by positivity

end W363
#print axioms W363.moment
#print axioms W363.radPos
#print axioms W363.atten
#print axioms W363.case12
#print axioms W363.closure
#print axioms W363.exitGap
#print axioms W363.linearNull
#print axioms W363.density
#print axioms W363.gauge
#print axioms W363.curvature
#print axioms W363.ricci
#print axioms W363.radiation
#print axioms W363.wave
#print axioms W363.ray
#print axioms W363.weighted
#print axioms W363.repair
#print axioms W363.matrixRepair
#print axioms W363.diagonal
#print axioms W363.calibration
#print axioms W363.thinned
#print axioms W363.finite
#print axioms W363.lower
#print axioms W363.obstruction
#print axioms W363.cavity
#print axioms W363.third
#print axioms W363.mediator
#print axioms W363.coneCounts
#print axioms W363.radar
#print axioms W363.scale
#print axioms W363.covariance
#print axioms W363.positivity
namespace W363

theorem angleWeight (a b c d : ℝ) :
 (a*c)*(b*d)=(a*d)*(b*c) := by ring

theorem arm (a b c d x y z w : ℝ) (ha : a≠0) (hb : b≠0) (hc : c≠0) (hd : d≠0)
 (hz : z≠0) (hw : w≠0) :
 (a*c*x)*(b*d*y)/((a*d*z)*(b*c*w))=x*y/(z*w) := by
 field_simp
 ring

theorem times (x t u v : ℝ) :
 (x-t)*(u-x)-(x-t)*(v-x)=(x-t)*(u-v) := by ring

theorem intervalDerivative (a b h : ℝ) :
 (a+2*h*b)-(a+h*b)-(a+h*b)+a=0 := by ring

theorem transport (x f a b w : ℝ) (h : x^2*w=(a*b)^2)
 (hw : 0<w) (hf : f^2=(a*b)^2/w) : x^2=f^2 := by
 rw [hf]
 exact (eq_div_iff hw.ne').mpr h

theorem overlap (x y e : ℝ) (he : 0<e) (h : 1+e<x) (j : y≤1) : y<x := by linarith
end W363

#print axioms W363.angleWeight
#print axioms W363.arm
#print axioms W363.times
#print axioms W363.intervalDerivative
#print axioms W363.transport
#print axioms W363.overlap

namespace W363
theorem gram (x y : ℝ) :
 1+2*x*y-x^2-y^2-1= -(x-y)^2 := by ring
theorem gramFail (x y : ℝ) (hx : y<x) :
 1+2*x*y-x^2-y^2-1<0 := by
 rw [gram]
 exact neg_neg_of_pos (sq_pos_of_pos (by linarith : 0<x-y))
theorem robust (x y z : ℝ) (hx : x≥0.5351) (hy : y≤0.5095)
 (hz : z≥0.9999) : 2*(1-z)<(x-y)^2 := by
 nlinarith [sq_nonneg (x-y-0.0256)]
theorem phaseFactors (z s : ℝ) (hs : s^2=21) :
 (1+4/5*z+z^2/7)*7=(z+(14+s)/5)*(z+(14-s)/5) := by
 linear_combination (1/25)*hs
theorem survival : (1:ℝ)-(140/201)=61/201 := by norm_num
end W363

#print axioms W363.gram
#print axioms W363.gramFail
#print axioms W363.robust
#print axioms W363.phaseFactors
#print axioms W363.survival
