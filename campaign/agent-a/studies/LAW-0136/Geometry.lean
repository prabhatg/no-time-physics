import Std
namespace Geometry

-- Affine offsets and kinetic units. Negative pressure stored as magnitude.
theorem tilt (k h t : Int) (p : k*h=t) (w : Int) :
    k*h*w=t*w := by rw [p]
theorem restore (k t : Int) : k+(t-k)=t := by omega
theorem removeOffset (r p c k : Int) (e : r*p=k*k) :
    (r+c-c)*(p+c-c)=k*k := by simpa using e
theorem wrongOffset : (3+1 : Int)*(3+1) ≠ 3*3 := by decide
theorem distinct (t k : Int) (h : k≠t) : t-k≠0 := by omega
theorem octic (v b : Int) (s : v=5*b) (p : v=b) :
    v=0 ∧ b=0 := by omega
theorem noProjection (v b : Int) (h : v>0) :
    ¬ (v=5*b ∧ 2*v=6*b ∧ v=b) := by omega
theorem commonScale (a b : Int) : 8*a=8*b ↔ a=b := by omega

-- Common denominator units. z is the first-order Z contribution to A.
-- d is the change in the inverse stiffness in the same units.
def defect (a z d : Int) := 2*(a-z)-d
theorem protection (a z d : Int) : defect a z d=0 ↔ d=2*(a-z) := by
  unfold defect; omega
theorem counterterm (a z d c : Int) : defect (a+c) (z+c) d=defect a z d := by
  unfold defect; omega
theorem noCompensation (a z : Int) (h : z<a) : defect a z 0>0 := by
  unfold defect; omega
theorem canonical (w : Int) : (4+w)-6=w-2 := by omega
theorem residual (w : Int) (h : w>2) : (4+w)-6>0 := by omega
theorem pressures (a k : Int) : (a+k)-3*(a+k)+2*k = -2*a := by omega
theorem twoForms (a b c : Int) (p : 2*a=c) (q : 2*b=c) : a=b := by omega
theorem samePolarizationInsufficient (a b c : Int) (p : a=b) (q : 2*a>c) :
    2*b>c := by omega
theorem massScan (c d : Int) (h : d>0) (cal : c=16*d) : c≠d := by omega
theorem twoMassNull (a b : Int) (h : a=b) (j : a=16*b) : b=0 := by omega

-- Two-end charge and phase. A common field cancels from the relative coupling.
theorem relative (x y c : Int) : (x+c)-(y+c)=x-y := by omega
theorem oriented (x y : Int) : y-x= -(x-y) := by omega
theorem relativeNull (x y : Int) : x-y=0 ↔ x=y := by omega
theorem fork (target guess gap : Int) (hg : gap>0) :
    ¬ (guess=target ∧ guess=target+gap) := by omega
theorem countBand (x e a b : Int) (h : 2*e<b-a)
    (ha : x≤a+e) : x<b-e := by omega

def record (loss : Bool) (phase : Int) := if loss then none else some phase
theorem missing (a b : Int) : record true a=record true b := by rfl
theorem recover (a b : Int) : record false a=record false b ↔ a=b := by simp [record]
theorem phaseAlias (a b n p : Int) (h : a=b+n*p) : a%p=b%p := by
  rw [h, Int.add_emod]; simp
theorem overlap (a b d : Int) : (a+d)+(b-d)=a+b := by omega
theorem slope (a b d c : Int) (h : c=a+b+d) : c-d=a+b := by omega
theorem curvature (u v r s : Int) :
    (4*u+2*v+r+s)-2*(u+v+r+s)+(r+s)=2*u := by omega

#print axioms tilt
#print axioms restore
#print axioms removeOffset
#print axioms wrongOffset
#print axioms distinct
#print axioms octic
#print axioms noProjection
#print axioms commonScale
#print axioms protection
#print axioms counterterm
#print axioms noCompensation
#print axioms canonical
#print axioms residual
#print axioms pressures
#print axioms twoForms
#print axioms samePolarizationInsufficient
#print axioms massScan
#print axioms twoMassNull
#print axioms relative
#print axioms oriented
#print axioms relativeNull
#print axioms fork
#print axioms countBand
#print axioms missing
#print axioms recover
#print axioms phaseAlias
#print axioms overlap
#print axioms slope
#print axioms curvature
end Geometry
