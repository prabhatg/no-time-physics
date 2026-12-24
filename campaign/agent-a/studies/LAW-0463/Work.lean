import Mathlib
namespace L463
def edge (a b : ℚ) := a-b
theorem glue (a b c : ℚ) : edge a b + edge b c = edge a c := by
  unfold edge
  ring
theorem face8 (a b c d e f g h i : ℚ) :
    (edge a b + edge b c + edge c d + edge d e) +
    (edge e f + edge f g + edge g h + edge h i) = edge a i := by
  unfold edge
  ring
theorem timeGlue (a b c d e f : ℚ) :
    (edge a b-edge d e)+(edge b c-edge e f)=edge a c-edge d f := by
  unfold edge
  ring
theorem sourcePair (a b f g l s : ℚ) :
    (a+f-l*s)+(b+l*s-g)=a+b+edge f g := by
  unfold edge
  ring
theorem mixedKick (u v a b l : ℚ) :
    let t := l*(u+v)^3*(a+b)
    (u-t)+(v+t)=u+v := by ring
theorem midpoint (x z a b h s : ℚ)
    (H : z-x = -s*h*(b-a)/2) :
    z^2-x^2 = s*h*(a*((x+z)/2)-((x+z)/2)*b) := by
  linear_combination (z+x)*H
theorem quadrupole (f : ℚ) :
    f-2*f+f=0 ∧ 2*f-3*2*f+4*f=0 ∧ 4*f-9*2*f+16*f=2*f := by
  constructor <;> [ring; constructor <;> ring]
theorem continuity (a b c : ℚ) :
    (b-a)+(a-b)=0 ∧ -2*(b-a)+((b-a)-(a-b))=0 ∧
    (b-c)-(a-b)+(a-2*b+c)=0 := by
  constructor <;> [ring; constructor <;> ring]
theorem scalarWitness : edge (1:ℚ) (3/4) + edge (3/4) (1/4) = 3/4 ∧
    (1:ℚ)+1≠0 := by unfold edge; norm_num
theorem screen (x y z u v k : ℚ) (hk : k ≠ 0) (a : k*u=0) (b : k*v=0)
    (c : k*z=0) (d : x+y+z=0) : u=0 ∧ v=0 ∧ z=0 ∧ y= -x := by
  have h := (mul_eq_zero.mp c).resolve_left hk
  exact ⟨(mul_eq_zero.mp a).resolve_left hk, (mul_eq_zero.mp b).resolve_left hk,
         h, by linarith⟩
theorem kernel (a b d e f h l : ℚ)
    (p : b=0) (q : d=h) (r : f/2-e/2=0)
    (t : -a=e/2+f/6) (u : -e=(l-d)/2) :
    b=0 ∧ f=e ∧ h=d ∧ a= -2*e/3 ∧ l=d-2*e := by
  exact ⟨p,by linarith,q.symm,by linarith,by linarith⟩
theorem mass (a d x y z : ℚ) (s : x+y+z=0) :
    (d*x-2*a/3)+(d*y-2*a/3)+(d*z-2*a/3)= -2*a := by
  linear_combination d*s
theorem momentum (x y z a b c : ℚ) :
    -a*x-a*x-b*y-b*y-c*z-c*z= -2*(a*x+b*y+c*z) := by ring
theorem active (d p r : ℚ) (h : 2+d=0) : r-3*d*p/2=r+3*p := by
  linear_combination (-3*p/2)*h
theorem spinRotation (x y a b : ℚ) :
    (a^2-b^2)*x-2*a*b*y = a*(a*x-b*y)-b*(b*x+a*y) := by ring
theorem wave (k e s : ℚ) :
    k*(-k*e+k*s)+k*k*e=k^2*s := by ring
theorem screenPower (q : ℚ) :
    q-2*(q/3)+(1/2)*(2*q/15)=2*q/5 := by ring
theorem work (u v s k : ℚ) :
    u*(k*v-2*s)+v*(-k*u)= -2*u*s := by ring
theorem rangeCost (a b k : ℚ) (hk : k≠0) :
    ((k*a)^2+(k*b)^2)/k^2=a^2+b^2 := by
  field_simp
  <;> ring
theorem twoTones (k t : ℚ) (h : t*k^2=1) : t*(2*k)^2=4 := by
  linear_combination 4*h
theorem twoScales (k a b : ℚ) (h : a+b*k^2=1) (j : a+b*(2*k)^2=1) :
    a=1 ∧ b*k^2=0 := by constructor <;> linarith
theorem noFilter (q v : ℚ) (h : q*v=1) : q≠0 := by
  intro H
  rw [H] at h
  norm_num at h
theorem angle (a b : ℚ) : (2*a+b)-(a+b)=a := by ring
theorem ratio : ((2/3+2/5)/((2+6*(2/3)+2/5)/4):ℚ)=2/3 := by norm_num
theorem scale (a t r : ℚ) (h : a≠0) (u : t≠0) : (a*r)/(a*t)=r/t := by
  field_simp <;> ring
theorem linkProduct (x y l r u v : ℚ) :
    (x*v+y*r)/2-(x*u+y*l)/2=x*((v-u)/2)+y*((r-l)/2) := by ring
theorem localFlux (a b x y : ℚ) :
    (a*b+b*a)/2-(x*y+y*x)/2=a*b-x*y := by ring
end L463
#print axioms L463.glue
#print axioms L463.face8
#print axioms L463.timeGlue
#print axioms L463.sourcePair
#print axioms L463.mixedKick
#print axioms L463.midpoint
#print axioms L463.quadrupole
#print axioms L463.continuity
#print axioms L463.scalarWitness
#print axioms L463.screen
#print axioms L463.kernel
#print axioms L463.mass
#print axioms L463.momentum
#print axioms L463.active
#print axioms L463.spinRotation
#print axioms L463.wave
#print axioms L463.screenPower
#print axioms L463.work
#print axioms L463.rangeCost
#print axioms L463.twoTones
#print axioms L463.twoScales
#print axioms L463.noFilter
#print axioms L463.angle
#print axioms L463.ratio
#print axioms L463.scale
#print axioms L463.linkProduct
#print axioms L463.localFlux
