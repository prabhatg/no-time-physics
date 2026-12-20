import Mathlib
noncomputable section
namespace T361

theorem mixture (x y e : ℝ) :
 (1-e)*x^2+e*y^2-((1-e)*x+e*y)^2=e*(1-e)*(x-y)^2 := by ring

theorem shiftLoss (a b c d e : ℝ) :
 a^2+b^2+c^2+d^2-(((1-e)*a)^2+((1-e)*b+e*a)^2+
 ((1-e)*c+e*b)^2+((1-e)*d+e*c)^2)=
 e*d^2+e*(1-e)*(a^2+(b-a)^2+(c-b)^2+(d-c)^2) := by ring

theorem positiveLoss (d e q : ℝ) (he : 0 ≤ e) (hh : e ≤ 1) (hq : 0 ≤ q) :
 0 ≤ e*d^2+e*(1-e)*q :=
 add_nonneg (mul_nonneg he (sq_nonneg d)) (mul_nonneg (mul_nonneg he (sub_nonneg.mpr hh)) hq)

theorem step (x y a b : ℝ) :
 (1-b)*((1-a)*x+a*y)+b*((1-a)*y) =
 (1-a)*((1-b)*x+b*y)+a*((1-b)*y) := by ring

theorem readout (t : ℝ) : ((1+t)^2-(1-t)^2)/4 = t := by ring
theorem budget (t : ℝ) : ((1+t)^2+(1-t)^2)/4+(1-t^2)/2=1 := by ring
theorem split (x y : ℝ) : ((x+y)/2)^2+((x-y)/2)^2=(x^2+y^2)/2 := by ring
theorem recover (d t : ℝ) : (d+t)/2 + (d-t)/2 = d ∧ (d+t)/2-(d-t)/2=t :=
 by constructor <;> ring
theorem bias (a b x y : ℝ) (ha : a ≠ 0) (h : a+b ≠ 0) :
 (x+y)/(a+b)-x/a = (a*y-b*x)/(a*(a+b)) := by
 field_simp
 ring

theorem centered (p q s t : ℝ) :
 p*s+q*t-(p+q)*(s+t)/2=(p-q)*(s-t)/2 := by ring
theorem calibrationRival (a b c d t : ℝ) :
 (a+t)+(b-t)=a+b ∧ (c-t)+(d+t)=c+d ∧
 (a+t)-(b-t)-(c-t)+(d+t)=a-b-c+d+4*t := by
 constructor
 · ring
 constructor <;> ring

theorem generator (m s z u : ℝ) :
 m*(1-s)*(z-1)+m*(1-s)*(u-1)+m*s*(z*u-1)=
 m*(z-1)+m*(1+s*(z-1))*(u-1) := by ring

theorem layer (x : ℝ) :
 1-9*x+16*x^2/2-8*x^3/6 = 1-9*x+8*x^2-4*x^3/3 := by ring

theorem doubleRoot (x y : ℝ) :
 (x-y)^2=(x+y)^2-4*x*y := by ring

theorem nilInverse {R : Type} [Ring R] (w : R) (h : w^4 = 0) :
 (1-w)*(1+w+w^2+w^3)=1 := by
 calc
  _ = 1-w^4 := by noncomm_ring
  _ = 1 := by rw [h,sub_zero]

theorem path (a b c d e f : ℝ) :
 f+d*a+e*(b+c*a)=f+d*a+e*b+e*c*a := by ring

theorem hidden (a b c d e f t : ℝ) :
 (f-t*a)+(d+t)*a+e*(b+c*a)=f+d*a+e*(b+c*a) := by ring

theorem actionWeight (n w e u : ℝ) :
 u*(n-e*w)=u*n-u*e*w := by ring

theorem phaseFreedom (a b t g : ℝ) :
 (a+t*g)-(b+t*g)=a-b := by ring

theorem relativePhase (a b t g h : ℝ) :
 (a+t*g)-(b+t*h)-(a-b)=t*(g-h) := by ring

theorem newtonFree (a b x : ℝ) (hx : x ≠ 0) (hab : a ≠ b) :
 a*x ≠ b*x := fun h => hab (mul_right_cancel₀ hx h)

theorem twoSources (a b x y : ℝ) : a*x+b*y-(a*y+b*x)=(a-b)*(x-y) := by ring

theorem sinkSign (x y a b : ℝ) (h : x < y) (k : b < a) :
 a*x+b*y < a*y+b*x := by
 nlinarith [mul_pos (sub_pos.mpr h) (sub_pos.mpr k)]

theorem firstLaw (p x y : ℝ) :
 p*x + (1-p)*y-y=p*(x-y) := by ring

theorem fourthScale (v d r : ℝ) (hr : r ≠ 0) :
 (v*r^4)*(d/r^4)=v*d := by
 field_simp
 ring

theorem variance (n p q : ℝ) :
 n*(p+q)-n*(p-q)^2=n*(p+q-(p-q)^2) := by ring

theorem inputCount : 3+2+9+4+1+1+1+1=(22 : ℕ) := by decide
end T361
#print axioms T361.mixture
#print axioms T361.shiftLoss
#print axioms T361.positiveLoss
#print axioms T361.step
#print axioms T361.readout
#print axioms T361.budget
#print axioms T361.split
#print axioms T361.recover
#print axioms T361.bias
#print axioms T361.centered
#print axioms T361.calibrationRival
#print axioms T361.generator
#print axioms T361.layer
#print axioms T361.doubleRoot
#print axioms T361.nilInverse
#print axioms T361.path
#print axioms T361.hidden
#print axioms T361.actionWeight
#print axioms T361.phaseFreedom
#print axioms T361.relativePhase
#print axioms T361.newtonFree
#print axioms T361.twoSources
#print axioms T361.sinkSign
#print axioms T361.firstLaw
#print axioms T361.fourthScale
#print axioms T361.variance
#print axioms T361.inputCount

open Filter Topology
namespace T361
/-- Once the Laplace integral bound is known, this yields the low-momentum limit. -/
theorem infrared (F : ℝ → ℝ) (C : ℝ)
 (h : ∀ z : ℝ, 0 < z → 1 - C * Real.sqrt z ≤ F z / z ∧ F z / z ≤ 1) :
 Tendsto (fun z => F z / z) (𝓝[>] (0 : ℝ)) (𝓝 1) := by
 have hs : Tendsto Real.sqrt (𝓝[>] (0 : ℝ)) (𝓝 0) := by
   simpa only [Real.sqrt_zero] using
     (Real.continuous_sqrt.continuousWithinAt (x := (0 : ℝ)) (s := Set.Ioi 0)).tendsto
 have hl : Tendsto (fun z : ℝ => 1 - C * Real.sqrt z) (𝓝[>] (0 : ℝ)) (𝓝 1) := by
   simpa using (tendsto_const_nhds (x := (1 : ℝ))).sub (hs.const_mul C)
 exact tendsto_of_tendsto_of_tendsto_of_le_of_le' hl tendsto_const_nhds
   (eventually_mem_nhdsWithin.mono fun z hz => (h z hz).1)
   (eventually_mem_nhdsWithin.mono fun z hz => (h z hz).2)

theorem scalarWeight (ξ : ℝ) : 6*(1/6-ξ)=1-6*ξ := by ring
theorem weylWeight : -6*(2/6-2/4 : ℝ)=1 := by norm_num
theorem gaugeWeight : 6*(4/6-1-2/6 : ℝ) = -4 := by norm_num
theorem sm (x n : ℝ) : 4*(1-6*x)+45+n-4*12=1+n-24*x := by ring
theorem mssm (x : ℝ) : 98*(1-6*x)+61-4*12=111-588*x := by ring

theorem scaleChange (x k m : ℝ) : k*(2*x)^2/m=4*(k*x^2/m) := by ring
theorem masslessBound (z a G : ℝ) (hz : 0 < z) (ha : 0 < a)
 (h : 1/a+1/z ≤ G) : a/(a+z) ≤ 1-1/(a*G) := by
 have hg : 0 < G := lt_of_lt_of_le (by positivity) h
 field_simp at h ⊢
 rw [div_le_iff₀ (mul_pos ha hz)] at h
 rw [div_le_div_iff₀ (add_pos ha hz) (mul_pos ha hg)]
 nlinarith

theorem ghost (a z : ℝ) (h : a ≠ 0) (hz : z ≠ 0) (hw : z+4*a ≠ 0) :
 (z+2*a)^2/(a*z*(z+4*a))=1/a+1/z-1/(z+4*a) := by
 field_simp
 ring

theorem finiteTail (a z : ℝ) (ha : 0 < a) (hz : 0 < z) :
 1-(z+2*a)^2 / ((z+2*a)^2+z^2) < 1 := by
 exact sub_lt_self _ (by positivity)
end T361
#print axioms T361.infrared
#print axioms T361.scalarWeight
#print axioms T361.weylWeight
#print axioms T361.gaugeWeight
#print axioms T361.sm
#print axioms T361.mssm
#print axioms T361.scaleChange
#print axioms T361.masslessBound
#print axioms T361.ghost
#print axioms T361.finiteTail
