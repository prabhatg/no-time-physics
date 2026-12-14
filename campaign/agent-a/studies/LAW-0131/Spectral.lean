import Std
namespace Spectral

-- Integer checks after clearing common denominators. No formal PDE assumptions hidden here.
theorem cancel (a x : Int) (p : a≠0) (h : a*x=0) : x=0 := by
  by_cases r : x=0
  · exact r
  · exact False.elim (Int.mul_ne_zero p r h)

theorem mixed (c v w r : Int) (pc : c≠0) (pv : v≠0) (pw : w≠0)
    (h : c*(v*(w*r))=0) : r=0 :=
  cancel w r pw (cancel v _ pv (cancel c _ pc h))

theorem sameRoot (u v a t : Int) (f : u*t=a) (g : a*t=v) :
    u*v=a*a := by
  rw [←g,Int.mul_left_comm u a,f]

theorem axis (a p q r m : Int) (nz : a≠0) (h : (p+a*r)*q=p*p)
    (d : a*m=q-p) : r*q+p*m=0 := by
  apply cancel a _ nz
  rw [Int.mul_add,Int.mul_left_comm a p,d,Int.mul_sub]
  rw [Int.add_mul, Int.mul_assoc a r q] at h
  omega

theorem curvature (a p q r k : Int) (eq : (p+a*r)*q=p*p)
    (one : p*q=k) : (a*r)*k=p*p*p-p*k := by
  have h := congrArg (fun x : Int => x*p) eq
  simp only [Int.mul_assoc] at h
  rw [Int.mul_comm q p,one,Int.add_mul,←Int.mul_assoc] at h
  omega

-- Supremum stability after the rectangle inequalities have been proved.
theorem absorb (m e d : Int) (h : 2*m≤m+e+d) : m≤e+d := by omega

theorem contract (m : Int) (pos : 0≤m) (h : 2*m≤m) : m=0 := by omega

theorem residual (a b m e d x y z : Int) (p : 0<a+b)
    (hx : x≤b*m+a*e) (hy : y≤a*m+b*e)
    (hz : z≤(a+b)*d) (eq : (a+b)*(2*m)≤x+y+z) :
    m≤e+d := by
  have h : (a+b)*(2*m)≤(a+b)*(m+e+d) := by
    simp only [Int.mul_add,Int.add_mul] at eq hz ⊢
    omega
  apply absorb m e d
  exact Int.le_of_mul_le_mul_left h p

-- 'two' is the analytical two-coordinate continuation implication on a slice.
-- The kernel establishes that repeated spectator extension suffices in any rank.
def Slice {α : Type} (good : Option α → List α → Prop) (s : List α) :=
  ∀ u, good u s

theorem allSlices {α : Type} (good : Option α → List α → Prop)
    (base : Slice good [])
    (two : ∀ (s : List α) (z : α), Slice good s → Slice good (z::s)) :
    ∀ s, Slice good s := by
  intro s
  induction s with
  | nil => exact base
  | cons z s ih => exact two s z ih

-- With a scale and curvature fixed, the normalized determinant factorizes.
theorem prefactor (u a b : Int) :
    u+u*(a*b-1)=u*a*b := by
  rw [Int.mul_sub,Int.mul_one,Int.mul_assoc]; omega

theorem squareDiff (a b : Int) : (a+b)*(a-b)=a*a-b*b := by
  rw [Int.add_mul,Int.mul_sub,Int.mul_sub,Int.mul_comm b a]; omega

theorem nonzeroBranch (a b : Int) (h : a*a=b*b) (p : a+b≠0) : a=b := by
  have u := cancel (a+b) (a-b) p (by rw [squareDiff,h];omega)
  omega

theorem twoSpeeds (x : Int) (h : (4*x-100)*(25*x-400)=0) :
    x=25 ∨ x=16 := by
  by_cases u : 4*x-100=0
  · omega
  · have := cancel _ _ u h; omega

#print axioms cancel
#print axioms mixed
#print axioms sameRoot
#print axioms axis
#print axioms curvature
#print axioms absorb
#print axioms contract
#print axioms residual
#print axioms allSlices
#print axioms prefactor
#print axioms squareDiff
#print axioms nonzeroBranch
#print axioms twoSpeeds
end Spectral
