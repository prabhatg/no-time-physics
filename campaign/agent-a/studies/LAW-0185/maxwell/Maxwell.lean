import Std
namespace Maxwell
theorem ward (x y a b : Int) :
    (a-x)+(y-a)-((b-x)+(y-b))=0 := by omega

theorem sign (a b : Int) (ha : 0 < a) (hb : 0 ≤ b) :
    a+b ≠ 0 := by omega

theorem boost (a b d : Int) (ha : 0 < a) (hb : 0 ≤ b)
    (l : 25*a+9*b-30*d = 16*a) (r : 25*a+9*b+30*d = 16*a) :
    False := by omega

theorem stencil (a b c d : Int)
    (p : a+b+c+d=0) (q : 480*a+560*b+630*c+693*d=0)
    (r : 3*a+4*b+5*c+6*d=0) (t : 330*a+500*b+685*c+882*d=60) :
    a = -28 ∧ b = 96 ∧ c = -108 ∧ d = 40 := by omega

theorem existence :
    let a : Int := -28
    let b : Int := 96
    let c : Int := -108
    let d : Int := 40
    a+b+c+d=0 ∧ 480*a+560*b+630*c+693*d=0 ∧
    3*a+4*b+5*c+6*d=0 ∧ 330*a+500*b+685*c+882*d=60 := by decide

theorem strip (h d e : Int) (p : 2*h-d ≤ e) : 2*h ≤ e+d := by omega

theorem dominates (a b r : Int) (p : a ≤ -2*r) (q : b ≤ r) :
    a+b ≤ -r := by omega

#print axioms stencil
#print axioms boost
end Maxwell
