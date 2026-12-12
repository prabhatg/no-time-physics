import Std
namespace Junction
-- Abstract boundary peeling. Inner-product and invertibility hypotheses
-- establishing the zero boundary and the recurrence are mathematical inputs.
theorem empty (z : Nat → Prop) (outer : z 0) (first : z 1)
    (step : ∀ n, z n → z (n+1) → z (n+2)) : ∀ n, z n := by
  have pair : ∀ n, z n ∧ z (n+1) := by
    intro n
    induction n with
    | zero => exact ⟨outer,first⟩
    | succ n ih => exact ⟨ih.2,step n ih.1 ih.2⟩
  exact fun n => (pair n).1
-- Eliminate a right sector from a block source equation with linear maps given.
theorem eliminate {V : Type} (g h add : V → V) (l r : V)
    (first : l = add (g r)) (second : r=h l) : l=add (g (h l)) := by
  exact first.trans (congrArg (fun v => add (g v)) second)
-- A loop with a change of internal frame at the base point only conjugates.
theorem conjugate {V : Type} (U A B a b : V → V)
    (p : ∀ x, a (U x)=U (A x)) (q : ∀ x, b (U x)=U (B x)) (x : V) :
    b (a (U x))=U (B (A x)) := by rw [p,q]
theorem order {V : Type} (U A B : V → V)
    (inj : ∀ x y, U x=U y → x=y) (x : V) (d : A (B x) ≠ B (A x)) :
    U (A (B x)) ≠ U (B (A x)) := fun h => d (inj _ _ h)
-- Fixed denominator scalar algebra, no assumption of exact floating output.
theorem closure (a b c d e residual input : Int)
    (h : a+b+c+d+e+residual=input) :
    a+(b+c)+(d+e)=input-residual := by omega
theorem minimax (a b y e : Int) (x : y-a ≤ e) (z : b-y ≤ e) :
    b-a ≤ 2*e := by omega
theorem separation (a b y : Int) (x : a ≤ 6655) (z : b ≥ 7079) :
    y-a ≥ 212 ∨ b-y ≥ 212 := by omega
theorem swap (a b c d : Int) : b-c= -(c-b) ∧ a+b+c+d=d+c+b+a := by omega
theorem balance (p q : Int) : p+q+ (-(p+q))=0 := by omega
-- Exact additive phases in common integer units. Modulo 2π is discussed separately.
theorem rectangle (a b c d : Int) :
    (a+c)+(b+d)-(a+d)-(b+c)=0 := by omega
theorem singleFit (p q r s : Int) (h : s+p-r-q=0) : s=q+r-p := by omega
theorem obstruction (a b c d : Int) (h : a+d-b-c < 0) :
    ¬ ∃ x y z w : Int, a=x+z ∧ b=x+w ∧ c=y+z ∧ d=y+w := by
  rintro ⟨x,y,z,w,h1,h2,h3,h4⟩
  omega
theorem mixedSign (v c i j x y d : Int) (hv : v>0) (hc : c>0)
    (hi : i>0) (hj : j>0) (hx : x>0) (hy : y>0)
    (h : v*d + c*i*j + x*j + y*i=0) : d<0 := by
  have u := Int.mul_pos (Int.mul_pos hc hi) hj
  have w := Int.mul_pos hx hj
  have z := Int.mul_pos hy hi
  by_cases neg : d<0
  · exact neg
  · have m := Int.mul_nonneg (show 0 ≤ v by omega) (show 0 ≤ d by omega)
    omega
theorem mass40 (m0 m1 : Int) (p : 80*m0=4*(80-4)*20)
    (q : 80*m1=6*(80-6)*20) : m1-m0=35 := by omega
theorem mass100 (m0 m1 : Int) (p : 200*m0=4*(200-4)*50)
    (q : 200*m1=6*(200-6)*50) : m1-m0=95 := by omega
end Junction
