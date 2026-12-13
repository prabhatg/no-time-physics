import Std
namespace Collective

-- A cleared Cauchy bound for arbitrary finite lists.  Multiply both input
-- vectors by common denominators first. Rational weights can be repeated.
abbrev Row := Int × Int
def xx : List Row → Int
  | [] => 0
  | (a,_)::xs => a*a+xx xs
def yy : List Row → Int
  | [] => 0
  | (_,b)::xs => b*b+yy xs
def xy : List Row → Int
  | [] => 0
  | (a,b)::xs => a*b+xy xs

theorem square (x : Int) : 0≤x*x := by
  by_cases h : 0≤x
  · exact Int.mul_nonneg h h
  have k : 0≤ -x := by omega
  simpa only [Int.neg_mul,Int.mul_neg,Int.neg_neg] using Int.mul_nonneg k k

theorem scale (u v x y : Int) :
    (u*x-v*y)*(u*x-v*y)=u*u*(x*x)+v*v*(y*y)-2*(u*v)*(x*y) := by
  rw [Int.sub_mul,Int.mul_sub,Int.mul_sub,Int.mul_comm (v*y) (u*x)]
  simp only [Int.mul_assoc,Int.mul_left_comm x u,Int.mul_left_comm x v,Int.mul_left_comm y v]
  omega

theorem sumSquares (u v : Int) (xs : List Row) :
    0 ≤ u*u*xx xs + v*v*yy xs - 2*(u*v)*xy xs := by
  induction xs with
  | nil => simp [xx,yy,xy]
  | cons p xs ih =>
    obtain ⟨x,y⟩ := p
    have q := square (u*x-v*y)
    rw [scale] at q
    simp only [xx,yy,xy,Int.mul_add]
    omega

theorem cauchy (xs : List Row) (p : 0<yy xs) : xy xs*xy xs≤xx xs*yy xs := by
  have h := sumSquares (yy xs) (xy xs) xs
  have j : 0≤yy xs*(xx xs*yy xs-xy xs*xy xs) := by
    rw [Int.mul_sub]
    rw [Int.mul_assoc (yy xs) (yy xs) (xx xs), Int.mul_comm (yy xs) (xx xs),
        Int.mul_comm (xy xs * xy xs) (yy xs),
        Int.mul_assoc 2, Int.mul_assoc (yy xs)] at h
    omega
  apply Classical.byContradiction
  intro g
  have k := Int.mul_pos p (show 0<xy xs*xy xs-xx xs*yy xs by omega)
  rw [Int.mul_sub] at k j
  omega

-- Unit-normalized block: t = sqrt(1-z²) after scaling by b.
theorem deficit (t z b : Int) (r : t*t+z*z=b*b) (h : 0≤t) (k : t≤b) :
    z*z ≤ 2*(b*(b-t)) ∧ b*(b-t) ≤ z*z := by
  have a := square (b-t)
  have c := Int.mul_nonneg h (show 0≤b-t by omega)
  simp only [Int.sub_mul,Int.mul_sub,Int.mul_comm t b] at *
  omega

theorem evenOdd (x y : Int) :
    (x+y)*(x+y)-(x-y)*(x-y)=4*(x*y) := by
  simp only [Int.add_mul,Int.sub_mul,Int.mul_sub,Int.mul_add,Int.mul_comm y x]
  omega

#print axioms square
#print axioms scale
#print axioms sumSquares
#print axioms cauchy
#print axioms deficit
#print axioms evenOdd
end Collective
