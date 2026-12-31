import Mathlib
namespace L501
variable (a b c d e f g h j k l m n p q r s t u v w x y z : ℝ)
-- Route differences, graph potentials and the four observable coefficients.
theorem reassign : (a+x)-(b+y)+(r-x+y)=a-b+r := by ring
theorem twoRoutes : (a-b+r)-(a-b+s)=r-s := by ring
theorem twoBlind (h1 : a+r=b+s) (h2 : a+t=b+u) :
    s-r=a-b ∧ u-t=a-b := by constructor <;> linarith
theorem tap (h1 : a+r=b+s) (h2 : a+t=b+u) (h3 : a=b) :
    r=s ∧ t=u := by constructor <;> linarith
theorem split (h1 : a+b+r=c+d+s) (h2 : a+b+t=c+d+u) (h3 : r=s) :
    t=u ∧ a+b=c+d := by constructor <;> linarith
theorem separate (h1 : a+b=c+d) (h2 : a=c) : b=d := by linarith
theorem mirrorTime : ((a+b*t)+(a+b*(2*s-t)))/2=a+b*s := by ring
theorem takeA : ((a+b+c+d)+(a+b-c-d)+(a-b+c-d)+(a-b-c+d))/4=a := by ring
theorem takeB : ((a+b+c+d)+(a+b-c-d)-(a-b+c-d)-(a-b-c+d))/4=b := by ring
theorem takeC : ((a+b+c+d)-(a+b-c-d)+(a-b+c-d)-(a-b-c+d))/4=c := by ring
theorem takeD : ((a+b+c+d)-(a+b-c-d)-(a-b+c-d)+(a-b-c+d))/4=d := by ring
theorem residual : (a+b+c+d)+e-(a+b+c+d+f)=e-f := by ring
theorem commonRoute : (a+b+c+d)+e=(a+e)+b+c+d := by ring
theorem changeSign : (a+(b+x))-(a+(b-x))=2*x := by ring
theorem crossClock : (a+b)-(a+c)-(d+b)+(d+c)=0 := by ring
theorem field (hr : r≠0) : (r*(t-x)-r*(s-y))/r=t-s-(x-y) := by
  field_simp
  <;> ring
theorem closedPhase : ((b-a)+(c-b)+(a-c))=0 := by ring
theorem tag : (a-(b-d))-(a-b)=d := by ring
theorem pathBlind : (a-(b-d))-(a-(b-d))=0 := by ring
theorem dwell : (a+d)+(b-d)=a+b := by ring
theorem calScale (hv : v≠0) (hx : x≠0) : x*a/(x*v)=a/v := by
  field_simp <;> ring
-- Local mixing and sensitivity in the two-channel block.
theorem secular (h : s^2=(a-b)^2+4*g^2) :
    ((a+b-s)/2-a)*((a+b-s)/2-b)=g^2 := by linear_combination h/4
theorem secularPlus (h : s^2=(a-b)^2+4*g^2) :
    ((a+b+s)/2-a)*((a+b+s)/2-b)=g^2 := by linear_combination h/4
theorem tracePair : (a+b-s)/2+(a+b+s)/2=a+b := by ring
theorem participation (hs : s^2=d^2+4*g^2) :
    (s-d)*(s+d)=4*g^2 := by nlinarith
theorem positiveSplit (hs : s^2=d^2+4*g^2) (hg : 0<g) : d^2<s^2 := by nlinarith
theorem slope (h : s*t=d*(u-v)+4*g*w) :
    2*s*((u+v-t)/2)=(s-d)*u+(s+d)*v-4*g*w := by linarith
theorem mobile (hs : s≠0) (hp : 2*s*p=s-d)
    (h : 2*s*a=(s-d)*u+(s+d)*v) : a=p*u+(1-p)*v := by
  apply mul_left_cancel₀ (show 2*s≠0 by exact mul_ne_zero (by norm_num) hs)
  linear_combination h + (v-u)*hp
theorem fraction (hs : s≠0) (hp : 2*s*p=s-d)
    (h : s^2=d^2+4*g^2) : (s*p)*(s*(1-p))=g^2 := by
  linear_combination h/4 + ((s+d)-2*s*p)*hp/4
theorem massGap :
    (p*b+(1-p)*a)*(p*a+(1-p)*b)-a*b=p*(1-p)*(a-b)^2 := by ring
theorem gapPositive (hp : 0<p) (hq : p<1) (hne : a≠b) :
    a*b<(p*b+(1-p)*a)*(p*a+(1-p)*b) := by
  have h : 0<p*(1-p)*(a-b)^2 := by
    have hx : 0<1-p := by linarith
    have hy : a-b≠0 := sub_ne_zero.mpr hne
    positivity
  linarith [massGap a b p]
theorem averageMomentum :
    (p*b*x^2+(1-p)*a*y^2)*(p*a+(1-p)*b)-a*b*(p*x+(1-p)*y)^2 =
    p*(1-p)*(b*x-a*y)^2 := by ring
theorem bothBands : (p*u+(1-p)*v-w)+((1-p)*u+p*v+w)=u+v := by ring
theorem detuningOdd :
    ((d+a)^2+4*g^2)-((-d+a)^2+4*g^2)=4*d*a := by ring
theorem detuningEven :
    ((d+a)^2+4*g^2)+((-d+a)^2+4*g^2)=2*(d^2+a^2+4*g^2) := by ring
theorem uniqueBare (hd : d≠0)
    (h1 : (d+a)^2+4*g^2=(d+b)^2+4*h^2)
    (h2 : (-d+a)^2+4*g^2=(-d+b)^2+4*h^2) :
    a=b ∧ g^2=h^2 := by
  have he : a=b := by
    apply mul_left_cancel₀ hd
    linear_combination (h1-h2)/4
  rw [he] at h1
  exact ⟨he,by linarith⟩
theorem inferDiag (h1 : a+b=c+d) (h2 : a-b=c-d) :
    a=c ∧ b=d := by constructor <;> linarith
theorem biased (hd : d≠0) :
    (((d+a)^2+4*g^2)-((-d+a)^2+4*h^2))/(4*d) = a+(g^2-h^2)/d := by
  field_simp
  <;> ring
theorem evenTest : (((d+a)^2+4*g^2)+((-d+a)^2+4*g^2))-2*(a^2+4*g^2)=2*d^2 := by ring
theorem pathTranslation (hu : x^2+y^2=1) : (x*g)^2+(y*g)^2=g^2 := by
  linear_combination g^2*hu
theorem phaseBlind (h : u^2+v^2=1) :
    (a*u-b*v)^2+(b*u+a*v)^2=a^2+b^2 := by linear_combination (a^2+b^2)*h
theorem adversary : (5:ℝ)/9-2*(8/45)=1/5 ∧ (5:ℝ)/9+2*(8/45)=41/45 := by norm_num
theorem freshDetuning : (1:ℝ)/5+4/45-16/45= -1/15 := by norm_num
theorem fakeBoth : (5:ℝ)/9-16/45=1/5 := by norm_num
theorem finiteEntry (h : g^2=x*(x+d)) :
    (x-e)*(x-e+d+t)-g^2=(x-e)*t-e*(2*x+d-e) := by
  rw [h]; ring
theorem endpointTransfer (ha : a≠0) (hb : b≠0) :
    (b/a)^2 * (a/b)^2=1 := by field_simp
theorem parabolic (h : p^2=2*m*e) (hv : m*v=p) : m^2*v^2=2*m*e := by
  rw [← mul_pow,hv,h]
theorem coherentWeight (h : a+b=1) : a*u+b*v=v+a*(u-v) := by
  linear_combination v*h
theorem ringAmplitude (h : a^2+b^2=1) (k : x^2+y^2=1) :
    (a*x)^2+(a*y)^2+b^2=1 := by linear_combination h+a^2*k
theorem finiteResponse (hs : s^2=1-c^2*x^2) (hc : c^2+b^2=1)
    (hx : x^2+y^2=1) : s^2-(c*y)^2=b^2 := by
  linear_combination hs-hc-c^2*hx
theorem phaseUnit (h : x^2+y^2=1) : 2*x^2-1=x^2-y^2 := by linarith
theorem scoreBudget : (1:ℝ)-(4/5)^2< (1/2)^2+(1/2)^2 := by norm_num
theorem oldLoop : ((1:ℝ)/9*(1/5)+(1/5)*(1/5)+(1/5)*(1/9)-(1/9)*(1/5)*(1/5))/2=1/25 := by norm_num
end L501

#print axioms L501.reassign
#print axioms L501.twoRoutes
#print axioms L501.twoBlind
#print axioms L501.tap
#print axioms L501.split
#print axioms L501.separate
#print axioms L501.mirrorTime
#print axioms L501.takeA
#print axioms L501.takeB
#print axioms L501.takeC
#print axioms L501.takeD
#print axioms L501.residual
#print axioms L501.commonRoute
#print axioms L501.changeSign
#print axioms L501.crossClock
#print axioms L501.field
#print axioms L501.closedPhase
#print axioms L501.tag
#print axioms L501.pathBlind
#print axioms L501.dwell
#print axioms L501.calScale
#print axioms L501.secular
#print axioms L501.secularPlus
#print axioms L501.tracePair
#print axioms L501.participation
#print axioms L501.positiveSplit
#print axioms L501.slope
#print axioms L501.mobile
#print axioms L501.fraction
#print axioms L501.massGap
#print axioms L501.gapPositive
#print axioms L501.averageMomentum
#print axioms L501.bothBands
#print axioms L501.detuningOdd
#print axioms L501.detuningEven
#print axioms L501.uniqueBare
#print axioms L501.inferDiag
#print axioms L501.biased
#print axioms L501.evenTest
#print axioms L501.pathTranslation
#print axioms L501.phaseBlind
#print axioms L501.adversary
#print axioms L501.freshDetuning
#print axioms L501.fakeBoth
#print axioms L501.finiteEntry
#print axioms L501.endpointTransfer
#print axioms L501.parabolic
#print axioms L501.coherentWeight
#print axioms L501.ringAmplitude
#print axioms L501.finiteResponse
#print axioms L501.phaseUnit
#print axioms L501.scoreBudget
#print axioms L501.oldLoop
