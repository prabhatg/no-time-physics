import Std
namespace Cone

-- Cleared integer algebra. Under the cone hypothesis the transverse residual
-- is a nonsingular 2 by 2 system whenever e²+b² is nonzero.
theorem cancel (d x : Int) (nd : d ≠ 0) (h : d*x=0) : x=0 := by
  apply Classical.byContradiction
  intro hx
  exact Int.mul_ne_zero nd hx h

theorem square (x : Int) : 0≤x*x := by
  by_cases h : 0≤x
  · exact Int.mul_nonneg h h
  · have := Int.mul_nonneg (show 0≤ -x by omega) (show 0≤ -x by omega)
    rwa [Int.neg_mul,Int.mul_neg,Int.neg_neg] at this

theorem det (a b : Int) (nz : a≠0 ∨ b≠0) : a*a+b*b≠0 := by
  have sa := square a
  have sb := square b
  rcases nz with h|h
  · have := Int.mul_ne_zero h h; omega
  · have := Int.mul_ne_zero h h; omega

theorem eliminate (e b x y : Int) (nz : e≠0 ∨ b≠0)
    (p : e*x+b*y=0) (q : b*x-e*y=0) : x=0 := by
  have a := congrArg (fun n : Int => e*n) p
  have c := congrArg (fun n : Int => b*n) q
  simp only [Int.mul_add, Int.mul_sub, Int.mul_zero] at a c
  rw [Int.mul_left_comm b e y] at c
  apply cancel (e*e+b*b) x (det e b nz)
  rw [Int.add_mul,Int.mul_assoc,Int.mul_assoc]; omega

theorem invert (e b x y : Int) (nz : e≠0 ∨ b≠0)
    (p : e*x+b*y=0) (q : b*x-e*y=0) : x=0 ∧ y=0 :=
  ⟨eliminate e b x y nz p q, eliminate b e y x (Or.symm nz) (by omega) (by omega)⟩

theorem full (e b a h c : Int) (nz : e≠0 ∨ b≠0)
    (p : e*(e*a+b*h)+b*(e*h+b*c)=0)
    (q : b*(e*a+b*h)-e*(e*h+b*c)=0)
    (r : e*(b*a-e*h)+b*(b*h-e*c)=0)
    (s : b*(b*a-e*h)-e*(b*h-e*c)=0) :
    a=0 ∧ h=0 ∧ c=0 := by
  obtain ⟨u,v⟩ := invert e b _ _ nz p q
  obtain ⟨w,z⟩ := invert e b _ _ nz r s
  exact ⟨eliminate e b a h nz u w,invert e b h c nz v z⟩

theorem parity (v : Int) (p : v= -v) : v=0 := by omega
theorem transverse (x y z n : Int) (sym : x*y-z*z=n*n) (p : z=0) :
    x*y=n*n := by rw [p] at sym; simp at sym; exact sym

theorem speed (x deriv : Int) (nx : x≠0) (h : 2*(x*deriv)=0) : deriv=0 :=
  cancel x deriv nx (by omega)

theorem reciprocal (a b c : Int) (p : b≠0) (eq : a*b=c*b) : a=c := by
  have w := cancel b (a-c) p (by rw [Int.mul_sub,Int.mul_comm b a,Int.mul_comm b c]; omega)
  omega

theorem affine (f : Nat → Int) (a : Int) (step : ∀ n,f (n+1)-f n=a) (n : Nat) :
    f n=f 0+(n:Int)*a := by
  induction n with
  | zero => simp
  | succ n ih =>
    have := step n
    rw [Int.natCast_succ,Int.add_mul,Int.one_mul]; omega
end Cone
#print axioms Cone.cancel
#print axioms Cone.square
#print axioms Cone.det
#print axioms Cone.eliminate
#print axioms Cone.invert
#print axioms Cone.full
#print axioms Cone.parity
#print axioms Cone.transverse
#print axioms Cone.speed
#print axioms Cone.reciprocal
#print axioms Cone.affine
