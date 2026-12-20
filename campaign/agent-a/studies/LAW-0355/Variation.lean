import Mathlib
namespace V355
open Finset
noncomputable section
variable {V E : Type} [Fintype E] [DecidableEq V]

def div (tail head : E → V) (J : E → ℝ) (v : V) : ℝ :=
  ∑ e, J e * ((if tail e = v then 1 else 0) - (if head e = v then 1 else 0))

-- Invariance for every infinitesimal gauge change on a finite network
-- gives pointwise conservation, including parallel edges and loops.
theorem noether (tail head : E → V) (J : E → ℝ)
    (h : ∀ f : V → ℝ, ∑ e, J e * (f (tail e)-f (head e)) = 0) (v : V) :
    div tail head J v = 0 := h (fun i => if i = v then 1 else 0)

theorem exactVariation (g : ℝ → ℝ) (d : ℝ)
    (h : ∀ t, g t = g 0) (hd : HasDerivAt g d 0) : d = 0 := by
  have he : g = fun _ => g 0 := funext h
  exact hd.unique (he.symm ▸ hasDerivAt_const (0:ℝ) (g 0))

theorem integrated (tail head : E → V) (J : E → ℝ) (act : (V → ℝ) → ℝ → ℝ)
    (inv : ∀ f t, act f t = act f 0)
    (der : ∀ f, HasDerivAt (act f) (∑ e, J e * (f (tail e)-f (head e))) 0)
    (v : V) : div tail head J v = 0 :=
  noether tail head J (fun f => exactVariation _ _ (inv f) (der f)) v

theorem offShell [Fintype V] (tail head : E → V) (J : E → ℝ) (R : V → ℝ)
    (h : ∀ f : V → ℝ, (∑ e, J e * (f (tail e)-f (head e))) +
      ∑ i, R i * f i = 0) (v : V) : div tail head J v = -R v := by
  have b := h (fun i => if i = v then 1 else 0)
  have e : div tail head J v + R v = 0 := by
    unfold div
    simpa only [mul_ite,mul_one,mul_zero,Finset.sum_ite_eq',Finset.mem_univ,if_true] using b
  linarith

theorem exterior (tail head : E → V) (J : E → ℝ) (inside : V → Prop)
    [DecidablePred inside] (h : ∀ f : V → ℝ, (∀ v, ¬inside v → f v = 0) →
     ∑ e, J e * (f (tail e)-f (head e)) = 0) (v : V) (h₀ : inside v) :
     div tail head J v = 0 := by
  apply h (fun i => if i = v then 1 else 0)
  intro i hi
  exact if_neg (fun (e : i = v) => hi (e.symm ▸ h₀))

theorem mixed (tail head : E → V) (J K : E → ℝ) (v : V)
    (a : div tail head J v=0) (b : div tail head K v=0) :
    div tail head (fun e => J e - K e) v = 0 := by
  unfold div at *
  simp_rw [sub_mul,Finset.sum_sub_distrib,a,b,sub_zero]

theorem loopPhase (a b c d p q r s : ℝ) :
    (a+p-q)+(b+q-r)-(c+p-s)-(d+s-r)=a+b-c-d := by ring
theorem phaseTerm (x y a p q : ℝ) :
    (y+q)+(a+p-q)-(x+p)=y+a-x := by ring
theorem diamond (x : ℝ) : 3^4-4*(3:ℝ)^2+2-2*x=47-2*x := by ring
theorem detPositive (x : ℝ) (h : x≤1) : 0<47-2*x := by linarith
theorem linkDerivative (t : ℝ) :
    HasDerivAt (fun x : ℝ => Real.log ((47-2*Real.cos x)/45))
      (2*Real.sin t/(47-2*Real.cos t)) t := by
  have h := detPositive _ (Real.cos_le_one t)
  have g : (47-2*Real.cos t)/45 ≠ 0 := by positivity
  convert ((((Real.hasDerivAt_cos t).const_mul 2).const_sub 47).div_const 45).log g using 1
  field_simp

theorem statistic (v a d : ℝ) : (v+d)*a - v*a=d*a := by ring
theorem twoArm (t r : ℝ) : 1-(1-t*r)^2=2*t*r-t^2*r^2 := by ring
theorem slope (r : ℝ) : (-4)*(2*r-2*r^2)= -8*r*(1-r) := by ring
theorem meanScore (p h : ℝ) (hp : 0<p) : (h/p)*p=h := by field_simp
theorem varianceShift (s x m : ℝ) : s+2*x*m+x^2-(m+x)^2=s-m^2 := by ring
theorem gateMass (n : ℝ) : (n-1)*2=2*n-2 := by ring
theorem deleteScale (p : ℝ) : 2*p-3*(p/3)=p := by ring
theorem poissonDelete (u v g : ℝ) (h : 3*v=u) : (2*u-3*v)*g=u*g := by rw [← h];ring
theorem scoreMean (a b : ℝ) : (a-b)+(b-a)=0 := by ring
theorem ensemble {I : Type} [Fintype I] (w f g : I → ℝ)
    (h : ∑ i, w i * f i = ∑ i, w i * g i) :
    ∑ i, w i * (f i - g i) = 0 := by
  simp_rw [mul_sub,Finset.sum_sub_distrib,h,sub_self]
theorem traceMap (w h : ℝ) : ((w+h/4)+3*(w-h/12))/4=w := by ring
theorem shearMap (w h : ℝ) : 3*((w+h/4)-(w-h/12))=h := by ring
theorem curl (w h a b : ℝ) :
    b*(a*(w+h/4))-a*(b*(w-h/12))=a*b*h/3 := by ring
theorem notGradient (w h a b : ℝ) (ha : a≠0) (hb : b≠0) (hh : h≠0) :
    b*(a*(w+h/4))≠a*(b*(w-h/12)) := by
  apply sub_ne_zero.mp
  rw [curl]
  exact div_ne_zero (mul_ne_zero (mul_ne_zero ha hb) hh) (by norm_num)
theorem stressControl (a b x : ℝ) :
    a*(b^2*x)+b*(-a*b*x)=0 ∧ a*(-a*b*x)+b*(a^2*x)=0 := by constructor <;> ring
theorem white (q s : ℝ) : (q/2)^2*(s/16)=q^2*s/64 := by ring
theorem orderBound (v w : ℝ) (h : 8^3*w ≤ 2^3*v) : 64*w ≤ v := by linarith
theorem rmsBound (v w : ℝ) (hv : 0≤v)
    (h : 8^3*w^2 ≤ 2^3*v^2) : 8*w ≤ v := by nlinarith
theorem conservation (a b d : ℝ) (hp : a+b=0) (h : d=3*(a+b)) : d=0 := by linarith
theorem doubleCount (n x : ℝ) : 2*n*x*x-n*x^2=n*x^2 := by ring
theorem gain (a b x : ℝ) (h : b≠0) : a+b*((x-a)/b)=x := by field_simp
theorem poleSum (x y c l : ℝ) :
    3*l*((x-c)^2-(y-c)^2)=3*(x-y)*(l*(x-c)+l*(y-c)) := by ring
theorem poleSplit (x y c l : ℝ) : l*(x-c)-l*(y-c)=l*(x-y) := by ring
theorem centralMode (u v n : ℝ) (h : 3*v*(n-1)=u*(n-2)) :
    (n-1)*(2*u-3*v)=n*u := by linarith
theorem equalMean (x y a b : ℝ) (h : x+y=a+b) :
    x-a= -(y-b) := by linarith
-- Time and one spatial coordinate after summing over the remaining axes.
-- Test curl against x*y. D is the forward difference on a test function.
abbrev Test := ℤ → ℤ → ℝ
def dt (f : Test) : Test := fun x y => f (x+1) y - f x y
def ds (f : Test) : Test := fun x y => f x (y+1) - f x y
def quad : Test := fun x y => (x:ℝ)*y
def pair {I : Type} [Fintype I] (x y : I → ℤ) (a b c d : I → ℝ) (f : Test) :=
  ∑ i, (a i * dt (ds f) (x i) (y i) + b i * ds (ds f) (x i) (y i)
      - c i * dt (dt f) (x i) (y i) - d i * ds (dt f) (x i) (y i))
theorem moment {I : Type} [Fintype I] (x y : I → ℤ) (a b c d : I → ℝ) :
    pair x y a b c d quad = (∑ i, a i) - ∑ i, d i := by
  unfold pair
  rw [← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  simp only [dt,ds,quad,Int.cast_add,Int.cast_one]
  ring
theorem completion {I : Type} [Fintype I] (x y : I → ℤ) (a b c d : I → ℝ)
    (closed : ∀ f, pair x y a b c d f = 0) :
    ∑ i, a i = ∑ i, d i := by
  exact sub_eq_zero.mp ((moment x y a b c d).symm.trans (closed quad))
theorem compensation {I : Type} [Fintype I] (x y : I → ℤ) (a b c d r s : I → ℝ)
    (closed : ∀ f, pair x y (fun i => a i + r i) b c (fun i => d i + s i) f = 0) :
    (∑ i, r i) - ∑ i, s i = -((∑ i, a i) - ∑ i, d i) := by
  have h := completion x y _ b c _ closed
  simp only [Finset.sum_add_distrib] at h
  linarith
end
end V355
#print axioms V355.noether
#print axioms V355.exactVariation
#print axioms V355.integrated
#print axioms V355.offShell
#print axioms V355.exterior
#print axioms V355.mixed
#print axioms V355.loopPhase
#print axioms V355.phaseTerm
#print axioms V355.diamond
#print axioms V355.detPositive
#print axioms V355.linkDerivative
#print axioms V355.statistic
#print axioms V355.twoArm
#print axioms V355.slope
#print axioms V355.meanScore
#print axioms V355.varianceShift
#print axioms V355.gateMass
#print axioms V355.deleteScale
#print axioms V355.poissonDelete
#print axioms V355.scoreMean
#print axioms V355.ensemble
#print axioms V355.traceMap
#print axioms V355.shearMap
#print axioms V355.curl
#print axioms V355.notGradient
#print axioms V355.stressControl
#print axioms V355.white
#print axioms V355.orderBound
#print axioms V355.rmsBound
#print axioms V355.conservation
#print axioms V355.doubleCount
#print axioms V355.gain

#print axioms V355.poleSum
#print axioms V355.poleSplit
#print axioms V355.centralMode
#print axioms V355.equalMean

#print axioms V355.moment
#print axioms V355.completion
#print axioms V355.compensation
