import Std
namespace Inference

-- Action includes the observed outcome; a branch may have an unnormalized state.
variable {State Act Value : Type}
def history (step : Act → State → State) (s : State) (word : List Act) :=
  word.foldl (fun x a => step a x) s

theorem intertwine (f g : Act → State → State) (U : State → State)
    (h : ∀ a s, U (f a s) = g a (U s)) (word : List Act) (s : State) :
    U (history f s word) = history g (U s) word := by
  induction word generalizing s with
  | nil => rfl
  | cons a tail ih =>
    change U (history f (f a s) tail) = history g (g a (U s)) tail
    rw [ih,h]

theorem sameReadout (f g : Act → State → State) (U : State → State)
    (h : ∀ a s, U (f a s) = g a (U s)) (read : State → Value)
    (inv : ∀ s, read (U s) = read s) (word : List Act) (s : State) :
    read (history f s word) = read (history g (U s) word) := by
  rw [← intertwine f g U h,inv]

-- Algebra over integers after clearing denominators. No trigonometry assumed.
def proj (a b x y : Int) := a*x+b*y
theorem eliminate (a b c d x y : Int) :
    d*proj a b x y-b*proj c d x y=(a*d-b*c)*x := by
  unfold proj
  rw [Int.mul_add,Int.mul_add b,Int.sub_mul,Int.mul_assoc,Int.mul_assoc b,
      Int.mul_left_comm d b,Int.mul_left_comm d a]
  omega

theorem recoverFirst (a b c d x y u w : Int) (det : a*d ≠ b*c)
    (h : proj a b x y=proj a b u w) (k : proj c d x y=proj c d u w) : x=u := by
  have z : (a*d-b*c)*(x-u)=0 := by
    rw [Int.mul_sub,← eliminate a b c d x y,← eliminate a b c d u w,h,k]
    omega
  rcases Int.mul_eq_zero.mp z with e|e <;> omega

theorem twoAxes (a b c d x y u w : Int) (det : a*d ≠ b*c)
    (h : proj a b x y=proj a b u w) (k : proj c d x y=proj c d u w) : x=u ∧ y=w := by
  refine ⟨recoverFirst a b c d x y u w det h k, ?_⟩
  apply recoverFirst b a d c y x w u (Ne.symm det)
  · unfold proj at *
    omega
  · unfold proj at *
    omega

theorem kernel (a b c d : Int) (h : a*d=b*c) :
    proj a b b (-a)=0 ∧ proj c d b (-a)=0 := by
  unfold proj
  rw [Int.mul_neg, Int.mul_neg,Int.mul_comm b a,Int.mul_comm c b,Int.mul_comm d a]
  omega

theorem shell (A d : Int) : (A+d)+(A-d)=(A-d)+(A+d) := by omega
theorem signed (A d : Int) : (A+d)-(A-d)= -((A-d)-(A+d)) := by omega
theorem center : (1:Int)-289 = -144*2 ∧ (1:Int)+289 = 145*2 := by decide

theorem fit (a b u v : Int)
    (h : 4*a+9*b=4*u+9*v) (k : 4*a+5*b=4*u+5*v) : a=u ∧ b=v := by omega

theorem moment (base disp x p m : Int) (h : p=base+2*x) (g : m=base-2*x)
    (k : disp= -x) : p-m= -4*disp := by omega

theorem pulse (r w : Int) :
    ((1+w)*(1+w)+r*r)-((1-w)*(1-w)+r*r)=4*w := by
  simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.one_mul,Int.mul_one]
  omega

theorem loss (total v h z : Int) (g : total=v+h+z) :
    72*v+63*h+10*total+18*v+27*h+90*z=100*total := by omega

theorem errorBudget (a b : Nat) (h : 19*b ≤ a) : 20*b ≤ a+b := by omega
theorem calorimeter (q e m : Int) (a : 3*q=5*m) (b : 3*e=13*m) :
    e+q=6*m ∧ e<3*m+q ↔ 0<m := by omega

#print axioms intertwine
#print axioms sameReadout
#print axioms eliminate
#print axioms recoverFirst
#print axioms twoAxes
#print axioms kernel
#print axioms shell
#print axioms signed
#print axioms center
#print axioms fit
#print axioms moment
#print axioms pulse
#print axioms loss
#print axioms errorBudget
#print axioms calorimeter
end Inference

namespace Pulse
-- Recover the intensity coefficients from a finite Fourier map once its
-- nonvanishing multipliers and exact projections have been supplied.
theorem recover {I : Type} (b x y : I → Int)
    (nz : ∀ i, b i ≠ 0) (h : ∀ i, b i*x i = b i*y i) : x=y := by
  funext i
  have z : b i*(x i-y i)=0 := by rw [Int.mul_sub,h,Int.sub_self]
  rcases Int.mul_eq_zero.mp z with a|a
  · exact False.elim (nz i a)
  · omega

-- The four complex center settings. Variables represent differences between candidates.
theorem fourCenters (x y u v : Int) (rest : x+u=0) (plus : 4*x+u-y+4*v=0)
    (minus : 4*x+u+y-4*v=0) (third : 4*x+3*u-3*y+4*v=0) :
    x=0 ∧ y=0 ∧ u=0 ∧ v=0 := by omega

-- Rotation of the relative hopping phase can test an odd component.
theorem noSplit (x y k : Int) (nz : k ≠ 0) (h : k*x=k*y) : x=y := by
  have z : k*(x-y)=0 := by rw [Int.mul_sub,h,Int.sub_self]
  rcases Int.mul_eq_zero.mp z with a|a <;> omega

theorem hiddenReadout (x y z w : Int) (distinct : x≠y) (sum : x+y=z+w)
    (rev : x-y=w-z) : z=y ∧ w=x ∧ z≠x := by omega

#print axioms recover
#print axioms fourCenters
#print axioms noSplit
#print axioms hiddenReadout
end Pulse
