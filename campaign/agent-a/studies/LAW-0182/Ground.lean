import Std
namespace Ground
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- Immutable reference. Intertwining conditional on a family of fibre maps.
variable {R V : Type}
theorem pinLift (H : R → V → V) (A : V → V) (L : R → V → V)
    (inter : ∀ r v, H r (L r v) = L r (A v)) (v : V) :
    (fun r => H r (L r v)) = fun r => L r (A v) := by
  funext r
  exact inter r v
theorem pinSpectrum (P : V → Prop) (Q : R → V → Prop)
    (L D : R → V → V) (law : ∀ r v, P v ↔ Q r (L r v))
    (right : ∀ r v, L r (D r v) = v) (r : R) :
    (∃ v, P v) ↔ ∃ v, Q r v := by
  constructor
  · rintro ⟨v,h⟩
    exact ⟨L r v,(law r v).mp h⟩
  · rintro ⟨v,h⟩
    exact ⟨D r v,(law r _).mpr (by rw [right]; exact h)⟩
theorem dressed (b x y a p : Int) :
    (a+b-x)+(p+x-y)=a+p+b-y := by omega
theorem shift (x y h : Int) : (x+h)-(y+h)=x-y := by omega
theorem oddEven (a : Int) (h : a= -a) : a=0 := by omega
theorem split2 (x u : Int) : (x+u)*(x+u)+(-x+u)*(-x+u)=2*(x*x+u*u) := by poly
theorem split3 (x y u : Int) :
 (x+u)*(x+u)+(y-x+u)*(y-x+u)+(-y+u)*(-y+u) =
 x*x+(y-x)*(y-x)+y*y+3*u*u := by poly
theorem projected (b s t : Int) : (b+s)*(b+t)-b*b=b*(s+t)+s*t := by poly
theorem coeff (d h c : Int) :
  (d*d-1-h*h)*(d*d-1-h*h)-2*h*h*(1+c)=
  ((d-1)*(d-1)-h*h)*((d+1)*(d+1)-h*h)+2*h*h*(1-c) := by poly
theorem rotate (p q r s : Int) (a : p=q) (b : r=s) : p*s=q*r := by rw [a,b]
theorem common (p q r s x : Int) (h : p*s=q*r) :
    (p*x)*(s*x)=(q*x)*(r*x) := by
  rw [show p*x*(s*x)=(p*s)*(x*x) by poly,h]
  poly
theorem oddWinding (a : Int) (h : a<0) : a*a*a<0 :=
  Int.mul_neg_of_pos_of_neg (Int.mul_pos_of_neg_of_neg h h) h
theorem oneState (a b w : Int) : (a*a*w)*(b*b*w)-(a*b*w)*(a*b*w)=0 := by poly
theorem twoStates (a b c d : Int) :
 (a*a+c*c)*(b*b+d*d)-(a*b+c*d)*(a*b+c*d)=(a*d-b*c)*(a*d-b*c) := by poly
theorem image (x u v : Int) :
    x*((u+x*x*v)+(x*x*u+v))=(1+x*x)*(x*u+x*v) := by poly
theorem mixed (a b x y : Int) :
 (a+b)*(a*x*x+b*y*y)-(a*x+b*y)*(a*x+b*y)=a*b*(x-y)*(x-y) := by poly
theorem exactCorrection (a b p q w v : Int) (h : a*p=b*q) :
    a*w*(p*v)=b*v*(q*w) := by
  rw [show a*w*(p*v)=(a*p)*(w*v) by poly,h]
  poly
theorem periodAlias (g : Int → Int) (d : Int) (h : ∀ i, g (i+d)=g i) (i : Int) :
 g (i+d+d+d) - g i = 0 := by rw [h,h,h];omega
theorem staticDet (x : Int) : (2+x)*(2+x)-1=(1+x)*(3+x) := by poly
#print axioms pinLift
#print axioms pinSpectrum
#print axioms dressed
#print axioms shift
#print axioms oddEven
#print axioms split2
#print axioms split3
#print axioms projected
#print axioms coeff
#print axioms rotate
#print axioms common
#print axioms oddWinding
#print axioms oneState
#print axioms twoStates
#print axioms image
#print axioms mixed
#print axioms exactCorrection
#print axioms periodAlias
#print axioms staticDet
theorem speedDifference (A B u n : Int) :
  (B+u*n)*u-u*u*(A+n)=u*(B-u*A) := by poly
theorem thermalWeight (a : Int) :
    (1-a*a)-(1-a)*(1-a)=2*a*(1-a) := by poly
#print axioms speedDifference
#print axioms thermalWeight
