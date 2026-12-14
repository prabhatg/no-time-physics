import Std
namespace Ward

-- Scaled integrated and local trace equations.
theorem subtractTrace (l j d s : Int)
    (constraint : 4*l+j=4*d) :
    4*(l+s)=4*d-j+4*s := by omega

theorem shift (l j d s x : Int) (trace : 4*l+j=4*d) :
    4*(l-x)+(j+4*x)=4*d ∧ (l-x)+(s+x)=l+s := by omega

theorem selectedConstant (l r t u : Int) (eq : 4*l+t=4*r+u) :
    4*(l-r)=u-t := by omega

theorem commonOffset (x y c : Int) : (x+c)-(y+c)=x-y := by omega

-- Shift invariance of all relative actions for a nonzero density
-- implies equality of the corresponding volumes.
theorem fixedVolume (x y a b c : Int) (nz : c ≠ 0)
    (invariant : (x+c*a)-(y+c*b)=x-y) : a=b := by
  have he : c*(a-b)=0 := by rw [Int.mul_sub]; omega
  rcases Int.mul_eq_zero.mp he with e|e
  · exact False.elim (nz e)
  · omega

theorem sufficient (x y a b c : Int) (same : a=b) :
    (x+c*a)-(y+c*b)=x-y := by rw [same]; omega

-- The finite-difference test for an affine four-form coefficient.
theorem affine (f : Int → Int) (law : ∀ x y t, f (x+t)-f x=f (y+t)-f y)
    (x t : Int) : f (x+t)-f 0=(f x-f 0)+(f t-f 0) := by
  have h := law x 0 t
  rw [Int.zero_add] at h
  omega

theorem curvatureSplit (a c s p : Int)
    (sphere : s=a+24*c) (product : p=a+72*c) : p-s=48*c := by omega

theorem differentSpins (b f : Int) (spinor : 0 < f)
    (periodic : b-f=0) : b+f>0 := by omega

theorem positiveCut (a b c : Int) (sa : 0 ≤ a) (sb : 0 ≤ b)
    (sc : 0 < c) : a+b+c>0 := by omega

theorem allPairs {α : Type} (vol act : α → Int) (c : Int) (nz : c ≠ 0) :
    (∀ i j, (act i+c*vol i)-(act j+c*vol j)=act i-act j) ↔
    (∀ i j, vol i = vol j) := by
  constructor
  · intro h i j
    exact fixedVolume _ _ _ _ _ nz (h i j)
  · intro h i j
    exact sufficient _ _ _ _ _ (h i j)

-- Additional Weyl fields needed at the five distinct positive mass bins.
theorem states (ph ss ww zz hh : Nat)
    (p : 2*ph ≥ 14) (s : 2*ss ≥ 80) (w : 2*ww ≥ 6)
    (z : 2*zz ≥ 3) (h : 2*hh ≥ 1) : ph+ss+ww+zz+hh ≥ 53 := by omega

theorem padding : 2*(7+40+3+2+1)=92+12+2 := by decide

theorem balancedPair (b f n : Int) : (b+2*n)-(f+2*n)=b-f := by omega

theorem hypercharge :
    6*1+3*(-4:Int)+3*2+2*(-3)+6=0 ∧
    6*1^3+3*(-4:Int)^3+3*2^3+2*(-3)^3+6^3=0 ∧
    (2:Int)-4+2=0 ∧ (3:Int)-3=0 := by decide

theorem radiation (r p x : Int) : (r+3*x)-3*(p+x)=r-3*p := by omega

theorem conversion (r p v rp pp : Int) (energy : rp=r+v) (rad : 3*pp=3*p+v) :
    (r+v-3*(p-v))-(rp-3*pp)=4*v := by omega

theorem nonzeroInflow (j k b c s : Int) (changed : j ≠ k)
    (one : 4*b+j=s) (two : 4*c+k=s) : b ≠ c := by omega
end Ward
#print axioms Ward.subtractTrace
#print axioms Ward.shift
#print axioms Ward.selectedConstant
#print axioms Ward.commonOffset
#print axioms Ward.fixedVolume
#print axioms Ward.sufficient
#print axioms Ward.affine
#print axioms Ward.curvatureSplit
#print axioms Ward.differentSpins
#print axioms Ward.positiveCut
#print axioms Ward.allPairs
#print axioms Ward.states
#print axioms Ward.padding
#print axioms Ward.balancedPair
#print axioms Ward.hypercharge
#print axioms Ward.radiation
#print axioms Ward.conversion
#print axioms Ward.nonzeroInflow
