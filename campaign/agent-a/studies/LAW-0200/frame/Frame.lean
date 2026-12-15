import Std
namespace Frame

-- Cleared static shear inequality at one momentum by signed sum of squares.
theorem shearGap (x y u : Int) :
    (x+y)*(x+y+u)-(x-y)*(x-y) = 4*x*y + (x+y)*u := by
  rw [show 4*x=x+x+x+x by omega]
  simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.mul_comm]
  omega

-- A single volume term cannot cancel pressure and energy with the recorded signs.
theorem pressure (rho w c : Int) (h : rho>0) (g : w≥0) :
    rho+c ≠ 0 ∨ -w + 3*c ≠ 0 := by omega

-- The canonical lapse pair vertex is already second order in wave number.
theorem lapse (x y q : Int) :
    (x*x+y*y-q)-(x*y+y*x)=(x-y)*(x-y)-q := by
  simp only [Int.sub_mul,Int.mul_sub]
  omega

-- Uniform lapse derivative cancellation after on-shell calibration.
theorem redshift (g b t m : Int) (rest : g=b)
    (homogeneity : m+3*b= -t) :
    g-4*b-m=t := by omega

-- The off-shell denominator subtraction used by the divided difference.
theorem shift (x y r z : Int) :
    ((x+r)*(x+r)-z)-((y+r)*(y+r)-z) = (x-y)*(x+y+(r+r)) := by
  simp only [Int.sub_mul,Int.mul_sub,Int.mul_add,Int.add_mul,Int.mul_comm]
  omega

-- Every supported transition in a thermal shell obeys the same ratio.
theorem balance (l : List (Nat × Nat)) (a b : Nat)
    (h : ∀ z ∈ l, a*z.1=b*z.2) :
    a*(l.map Prod.fst).sum=b*(l.map Prod.snd).sum := by
  induction l with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons,List.sum_cons,Nat.mul_add]
    rw [h x (by simp),ih (fun y hy => h y (by simp [hy]))]

-- Traceless diagonal color weights have zero mixed response with unit charge.
theorem color (w : Int) : w+w-2*w=0 := by omega
#print axioms shearGap
#print axioms pressure
#print axioms lapse
#print axioms redshift
#print axioms shift
#print axioms balance
#print axioms color
end Frame

namespace Curvature
-- With a strict triangle inequality and a nonzero polarization, the two
-- induced static gradients have the same sign. No Einstein coefficient.
theorem obstruction (A B G : Int) (a : A>0) (b : B>0) :
    A≠4*G ∨ B≠ -4*G := by omega

theorem transfer (x y z a : Int) (lower : -a ≤ z) (xy : a=x*y)
    (hx : x>0) (hy : y>0) : z+2+3*(x*y)>0 := by
  have h := Int.mul_pos hx hy
  omega

theorem pair (x y q : Int) (bound : (x-y)*(x-y)<q) :
    x*x+y*y-q- (x*y+y*x)<0 := by
  rw [Frame.lapse]
  omega

#print axioms obstruction
#print axioms transfer
#print axioms pair
end Curvature
