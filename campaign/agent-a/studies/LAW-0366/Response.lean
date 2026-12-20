import Mathlib
noncomputable section
namespace W366
variable {ι : Type} [Fintype ι]

theorem residual (w x k : ι → ℝ) (a : ℝ) :
 (∑ i, w i * (x i-a*k i)^2) = (∑ i, w i*x i^2) -
 2*a*(∑ i, w i*x i*k i) + a^2*(∑ i, w i*k i^2) := by
 rw [Finset.mul_sum,Finset.mul_sum,← Finset.sum_sub_distrib,← Finset.sum_add_distrib]
 apply Finset.sum_congr rfl
 intro i _
 ring

theorem residualMin (v b d x : ℝ) (hd : 0 < d) :
 v - 2*x*b + x^2*d - (v-b^2/d) = d*(x-b/d)^2 := by
 field_simp
 ring
theorem project (v b d : ℝ) (hd : 0 < d)
 (h : ∀ x : ℝ, 0 ≤ v-2*x*b+x^2*d) : 0 ≤ v-b^2/d := by
 have m := residualMin v b d (b/d) hd
 rw [sub_self] at m
 nlinarith [h (b/d)]
theorem addLinear (v a d b : ℝ) (hd : 0 < d) :
 v+2*a*b+a^2*d-(b+a*d)^2/d=v-b^2/d := by field_simp;ring
theorem reflect (a b d : ℝ) :
 (b+a*d)^2=b^2 ↔ a*d=0 ∨ a*d= -2*b := by
 have t : (b+a*d)^2-b^2=(a*d)*(a*d+2*b) := by ring
 rw [← sub_eq_zero,t,mul_eq_zero,add_eq_zero_iff_eq_neg]
theorem sameUniform (k x : ι → ℝ) (a : ℝ) (h : ∑ i,k i=0) :
 ∑ i,(x i+a*k i)=∑ i,x i := by
 rw [Finset.sum_add_distrib,← Finset.mul_sum,h,mul_zero,add_zero]

section
variable {A : Type} [Ring A]
theorem palindrome (X Y W Xs Ys : A) (p : W*X=Xs*W) (q : W*Y=Ys*W) :
 W*(X*Y*X) = Xs*Ys*Xs*W := by
 calc
  _ = W*X*Y*X := by simp only [mul_assoc]
  _ = Xs*(W*Y)*X := by rw [p,mul_assoc Xs W Y]
  _ = Xs*Ys*(W*X) := by rw [q]; simp only [mul_assoc]
  _ = _ := by rw [p];simp only [mul_assoc]
theorem step (P W : A) (f : ℕ → A) (h : f 0=0)
 (recurrence : ∀ n, f (n+1)=f n*P+(W-W*P)) (n : ℕ) :
 f n=W-W*P^n := by
 induction n with
 | zero => simp [h]
 | succ n ih =>
   rw [recurrence,ih,pow_succ,sub_mul,← mul_assoc]
   abel
end

theorem station (a da p dp : ℝ) (h : da*p+a*dp=da) : a*dp=da-da*p := by linarith
theorem FDT (v u g b : ℝ) :
 g * (-b*g*v-(-b*g*u))= -b*g^2*(v-u) := by ring
theorem conditional (x y w t : ℝ) (hw : 0 < w) :
 (x*w/t)*(y/w)=(y*w/t)*(x/w) := by
 by_cases h : t=0
 · simp [h]
 · field_simp
   ring
theorem lazy : (1:ℚ)/2* (1/2)+1/2*(1/2)=1/2 := by norm_num
theorem conservation (x a b y : ℝ) : (x-a+b)+(y-b+a)=x+y := by ring
theorem tilted (v c l : ℝ) :
 v-(v-c^2/l)=c^2/l := by ring
theorem linearZero (x l : ι → ℝ) (a : ℝ) (p : ∑ i, x i=1) (q : ∑ i,l i=1) :
 ∑ i,a*(x i-l i)=0 := by rw [← Finset.mul_sum,Finset.sum_sub_distrib,p,q]; ring
theorem mode (b k f t : ℝ) :
 b-(f+k*(1-t))=(b-f)-k+k*t := by ring
theorem switch (v w : ℝ) (hv : 0.029 < v) (hw : w < 0.005) :
 0.016-v<0 ∧ 0<0.016-w := by constructor <;> linarith
theorem safe (v t : ℝ) (hv : v<0.030) (ht : 0≤t) : 0<0.04-(v-t) := by linarith
theorem relax (b v x y : ℝ) (h : y≤x) : b-(v-x)≥b-(v-y) := by linarith
theorem spectral (x : ℝ) (h : 0≤x) (j : x≤1) (n : ℕ) : x^(n+1)≤x^n := by
 rw [pow_succ]
 exact mul_le_of_le_one_right (pow_nonneg h _) j
theorem angle (a b k : ℝ) (ha : 0≤a) (hb : 0≤b) (hk : 0≤k) :
 0≤a*b*k := by positivity
theorem longMode (V D x : ℝ) (h : 0<V) (g : 0<D) :
 V/(1+x^2/D)>0 := by positivity
theorem staticInstability (B d c : ℝ) (h : 0<d) :
 B-c^2/d>0 ↔ B*d>c^2 := by
 rw [sub_pos,div_lt_iff₀ h]
theorem schur (k d c x y : ℝ) (h : 0 < d) :
 k*x^2+2*c*x*y+d*y^2=(k-c^2/d)*x^2+d*(y+c*x/d)^2 := by
 field_simp
 ring
theorem passive (b x y : ℝ) (hy : 0<y) (hb : b<0) : b-x^2/y<0 :=
 sub_neg_of_lt (lt_of_lt_of_le hb (by positivity))
theorem inertia (w h d c b : ℝ) (p : 0<d) (q : d<h) :
 c^2/d+b < w-c^2/(h-d) ↔ c^2*h < d*(h-d)*(w-b) := by
 have f : 0<h-d := by linarith
 have u : c^2/d+c^2/(h-d)=c^2*h/(d*(h-d)) := by field_simp;ring
 rw [show (c^2/d+b < w-c^2/(h-d)) ↔ c^2/d+c^2/(h-d)<w-b by constructor <;> intro t <;> linarith,u]
 exact div_lt_iff₀ (by positivity)
   |>.trans (by rw [mul_comm (w-b)])
theorem secondRoot (a b c : ℝ) (h : a*b<c^2) : a*b-c^2<0 := by linarith
theorem support (x y t : ℤ) (h : -t≤x ∧ x≤t) (j : -1≤y ∧ y≤1) :
 -(t+1)≤x+y ∧ x+y≤t+1 := by omega
theorem overlap (x y : ℝ) : (x+y)^2-(x-y)^2=4*x*y := by ring
theorem success (d k : ℝ) (h : 0<d) (p : d*k=1) : k=1/d := by
 rw [eq_div_iff h.ne',mul_comm,p]
theorem duration (p x v : ℝ) (h : p*x=v) (q : 0<p) : x=v/p := by
 rw [eq_div_iff q.ne',mul_comm,h]
theorem clockScale (r s t : ℝ) (h : s ≠ 0) : (r/s)*(t*s)=r*t := by field_simp;ring
theorem phase (c s a b : ℝ) (h : c^2+s^2=1) :
 (a*c-b*s)^2+(a*s+b*c)^2=a^2+b^2 := by
 linear_combination (a^2+b^2)*h
theorem port (q p : ℝ) : q*p+q*(1-p)=q := by ring
theorem gain (g x y : ℝ) (h : g ≠ 0) : g*x=g*y ↔ x=y := mul_right_inj' h
theorem pressure (e p t : ℝ) : (e+p)*t-p*t=e*t := by ring
theorem work (x y f : ℝ) : f*y-f*x=f*(y-x) := by ring
theorem signed (a b : ℝ) (p : a>0) (q : b>0) : -(a*b)<0 := by have := mul_pos p q; linarith
theorem stableZero (x y : ℝ) : x-y=0 ↔ x=y := sub_eq_zero
end W366
#print axioms W366.residual
#print axioms W366.residualMin
#print axioms W366.project
#print axioms W366.addLinear
#print axioms W366.reflect
#print axioms W366.sameUniform
#print axioms W366.palindrome
#print axioms W366.step
#print axioms W366.station
#print axioms W366.FDT
#print axioms W366.conditional
#print axioms W366.lazy
#print axioms W366.conservation
#print axioms W366.tilted
#print axioms W366.linearZero
#print axioms W366.mode
#print axioms W366.switch
#print axioms W366.safe
#print axioms W366.relax
#print axioms W366.spectral
#print axioms W366.angle
#print axioms W366.longMode
#print axioms W366.staticInstability
#print axioms W366.schur
#print axioms W366.passive
#print axioms W366.inertia
#print axioms W366.secondRoot
#print axioms W366.support
#print axioms W366.overlap
#print axioms W366.success
#print axioms W366.duration
#print axioms W366.clockScale
#print axioms W366.phase
#print axioms W366.port
#print axioms W366.gain
#print axioms W366.pressure
#print axioms W366.work
#print axioms W366.signed
#print axioms W366.stableZero
