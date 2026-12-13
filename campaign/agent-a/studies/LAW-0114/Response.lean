import Std
namespace Response
-- a,b scaled residues. s is the calibrated static response, t the tensor
-- response, q the scalar response, all in the same integer units.
theorem closure (a b s t q : Int) (mass : a+b=s) (light : a=2*t)
    (trace : a+2*b=2*q) : t+q=s ∧ b=2*q-s := by omega
theorem twoHelicity (a b s : Int) (mass : a+b=s)
    (nullTrace : a+2*b=0) : a=2*s ∧ b = -s := by omega
theorem positivity (a b s : Int) (mass : a+b=s) (shear : 0 ≤ a)
    (trace : 0 ≤ a+2*b) : 0 ≤ a ∧ a ≤ 2*s ∧ -s ≤ b ∧ b ≤ s := by omega
theorem staticAmbiguity : ∃ a b c d : Int, a+b=4 ∧ c+d=4 ∧ a ≠ c ∧
    0 ≤ a ∧ 0 ≤ c ∧ a+2*b=0 ∧ c+2*d>0 := by
  exact ⟨8,-4,6,-2,by decide⟩
-- For a rectangular sky basis these are transverse xx, yy, xy stresses.
theorem transverse (x y z : Int) :
    2*(x*x+y*y+2*z*z)-(x+y)*(x+y)=(x-y)*(x-y)+4*z*z := by
  simp only [Int.mul_add,Int.add_mul,Int.sub_mul,Int.mul_sub,Int.mul_comm y x,
    Int.mul_assoc]
  omega
-- Cancellation at null momentum of all time/longitudinal terms, including mixed xz and yz.
theorem conserved (e j k x y z : Int) :
    e*e-2*(j*j+k*k+e*e)+(x*x+y*y+e*e+2*(j*j+k*k+z*z)) =
      x*x+y*y+2*z*z := by rw [Int.mul_assoc 2 z z]; omega
-- Scaled integrated powers after angular averaging. Sphere = 15 q, shear = 6s-5q.
theorem normalize (s q sphere shear : Int) (i : sphere=15*q)
    (ii : shear=6*(s-q)+q) : 3*shear+sphere=18*s := by omega
theorem recover (s q r : Int) (ratio : r*(6*s-5*q)=15*q) :
    (15+5*r)*q=6*r*s := by
  simp only [Int.mul_sub,Int.add_mul,Int.mul_assoc,Int.mul_left_comm r 6,Int.mul_left_comm r 5] at *
  omega
-- Uniform-spacing spin clocks: fixed variance gives span squared linear in L.
theorem stock (old new budget : Nat) (invariant : new = 8*old)
    (limited : budget < 8*old) : budget < new := by omega
-- Square checks in micro-energy units, using conservative lower bounds on old half spans.
theorem bothOver : 5900^2 < 8*3055^2 ∧ 5900^2 < 8*2460^2 := by decide
theorem undo (j k c m g : Int) : g*(j+k-c-m)-g*(j-c)=g*(k-m) := by
  simp only [Int.mul_add,Int.mul_sub]
  omega
-- The link product telescopes for any list, including arbitrary backward excursions.
def traverse {I X : Type} (step : I → I → X → X) (i : I) (x : X) : List I → X
  | [] => x
  | j::js => traverse step j (step i j x) js
def lastAt {I : Type} (i : I) : List I → I
  | [] => i
  | j::js => lastAt j js
theorem path {I X : Type} (frame back : I → X → X)
    (inverse : ∀ i x, back i (frame i x) = x) (i : I) (x : X) (js : List I) :
    traverse (fun u v y => frame v (back u y)) i (frame i x) js =
    frame (lastAt i js) x := by
  induction js generalizing i with
  | nil => rfl
  | cons j js ih =>
    simp only [traverse,lastAt,inverse]
    exact ih j
-- Net signed flux across a cut, including the reverse cycle.
def flux (p : Int) : List Int → Int
  | [] => 0
  | x::xs => x-p + flux x xs
theorem integrated (xs : List Int) (p : Int) : flux p xs = lastAt p xs - p := by
  induction xs generalizing p with
  | nil => simp [flux,lastAt]
  | cons x xs ih =>
    rw [flux,lastAt,ih]; omega
#print axioms closure
#print axioms twoHelicity
#print axioms positivity
#print axioms staticAmbiguity
#print axioms transverse
#print axioms conserved
#print axioms normalize
#print axioms recover
#print axioms stock
#print axioms bothOver
#print axioms undo
#print axioms path
#print axioms integrated
end Response
