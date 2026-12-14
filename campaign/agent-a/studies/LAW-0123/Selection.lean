import Std
namespace Selection

theorem sq (x : Int) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · have g : 0 ≤ -x := by omega
    have m := Int.mul_nonneg g g
    rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at m
    exact m

theorem tangent (a x : Int) : 2*(a*x) ≤ a*a+x*x := by
  have h := sq (a-x)
  simp only [Int.sub_mul,Int.mul_sub] at h
  rw [Int.mul_comm x a] at h
  omega

-- Finite mixture of (x,h) points on/in a radius-R disk with
-- integer weights implemented by repetition, after clearing denominators.
def X (s : List (Int × Int)) : Int := (s.map Prod.fst).sum
def H (s : List (Int × Int)) : Int := (s.map Prod.snd).sum

theorem support (s : List (Int × Int)) (R a b : Int)
    (h : ∀ p ∈ s, p.1*p.1+p.2*p.2 ≤ R*R) :
    2*(a*X s+b*H s) ≤ (s.length : Int)*(a*a+b*b+R*R) := by
  induction s with
  | nil => simp [X,H]
  | cons p ps ih =>
    have i := ih (by intro q hq; exact h q (List.mem_cons_of_mem _ hq))
    have l := h p (by simp)
    have u := tangent a p.1
    have v := tangent b p.2
    unfold X H at *
    simp only [List.map_cons,List.sum_cons,List.length_cons,Int.natCast_add,
      Int.natCast_one,Int.add_mul,Int.mul_add,Int.one_mul] at *
    omega

theorem disk (s : List (Int × Int)) (R a b : Int)
    (h : ∀ p ∈ s, p.1*p.1+p.2*p.2 ≤ R*R)
    (size : 0 < (s.length : Int))
    (ha : X s=a*s.length) (hb : H s=b*s.length) :
    a*a+b*b ≤ R*R := by
  have t := support s R a b h
  rw [ha,hb,← Int.mul_assoc,← Int.mul_assoc b,← Int.add_mul,
      Int.mul_comm (s.length : Int),← Int.mul_assoc] at t
  have r := Int.le_of_mul_le_mul_right t size
  omega

-- Gram bound application to an anticommuting pair in scaled moments.
-- u is the second moment of the test, l the first, scale n.
theorem varianceDisk (n u l x h : Int) (pos : 0<n)
    (mean : l=x*x+h*h) (anti : u≤n*(x*x+h*h))
    (variance : l*l≤n*u) : x*x+h*h≤n*n := by
  by_cases p : l≤0
  · have := sq n; omega
  have b := Int.mul_le_mul_of_nonneg_left anti (show 0≤n by omega)
  rw [← mean,← Int.mul_assoc] at b
  rw [← mean]
  exact Int.le_of_mul_le_mul_right (Int.le_trans variance b) (by omega)

-- Counts in order (d,parity) = ++,+-,-+,--.
theorem fairTable (a b c d : Int) (fair : a+b=c+d) (zero : a+c=b+d) :
    a=d ∧ b=c := by omega

theorem selected (p m a b c d : Int) :
    2*(p*(a-b)+m*(c-d)) =
    (p+m)*(a-b+c-d)+(p-m)*(a-b-c+d) := by
  simp only [Int.add_mul,Int.sub_mul,Int.mul_add,Int.mul_sub]
  omega

theorem hiddenBound (a b c d : Int) (fair : a+b=c+d)
    (b0 : 0≤b) (d0 : 0≤d) :
    -(2*(b+d)) ≤ a-b-c+d ∧ a-b-c+d ≤ 2*(b+d) := by omega

theorem flip (p m a b : Int) :
    (p*a+m*b)+(m*a+p*b)=(p+m)*(a+b) := by
  simp only [Int.add_mul,Int.mul_add];omega

theorem readout (a b e f : Int) :
    (a*e+b*f)-(a*f+b*e)=(a-b)*(e-f) := by
  rw [Int.sub_mul,Int.mul_sub,Int.mul_sub];omega

theorem pure (x h r : Int) (hx : x=r) (disk : x*x+h*h≤r*r) : h=0 := by
  rw [hx] at disk
  have h0 := sq h
  have z : h*h=0 := by omega
  exact (Int.mul_eq_zero.mp z).elim id id
end Selection
#print axioms Selection.sq
#print axioms Selection.tangent
#print axioms Selection.support
#print axioms Selection.disk
#print axioms Selection.varianceDisk
#print axioms Selection.fairTable
#print axioms Selection.selected
#print axioms Selection.hiddenBound
#print axioms Selection.flip
#print axioms Selection.readout
#print axioms Selection.pure
