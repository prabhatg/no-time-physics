import Std
namespace Color188
set_option maxHeartbeats 4000000
macro "poly" : tactic => `(tactic|
  (try simp only [Int.add_mul,Int.mul_add,Int.sub_mul,Int.mul_sub,Int.neg_mul,Int.mul_neg,Int.mul_one,Int.one_mul]
   all_goals try simp only [Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
   all_goals try simp only [Int.reduceMul, ← Int.mul_assoc]
   all_goals omega))

-- A selected square contains an independent innovation bit.
theorem triangular (a b c h : Bool) :
    (a ^^ (a ^^ b ^^ c ^^ h) ^^ b ^^ c) = h := by
  cases a <;> cases b <;> cases c <;> cases h <;> decide

-- The transmitted sign cancels from the selected dependent face.
theorem noLeak (a b c : Bool) : (a ^^ (a ^^ b ^^ c) ^^ b ^^ c) = false := by
  cases a <;> cases b <;> cases c <;> decide

-- Left and right color-frame terms on a closed trace cancel cyclically.
theorem ward (a b c d : Int) :
    (a-b)+(b-c)+(c-d)+(d-a)=0 := by omega

theorem kernelCount (edges vertices comps pivots : Int) :
    edges-vertices+comps-pivots=(edges-pivots)-vertices+comps := by omega

-- For group commutator T(PQ(QP)†), difference of products is 2 x cross y.
theorem lagrange (a b c d e f : Int) :
   (a*a+b*b+c*c)*(d*d+e*e+f*f)-(a*d+b*e+c*f)*(a*d+b*e+c*f) =
    (b*f-c*e)*(b*f-c*e)+(c*d-a*f)*(c*d-a*f)+(a*e-b*d)*(a*e-b*d) := by poly

-- Pure imaginary quaternion units sum_r e_r A e_r on four components.
theorem contract (w i j k : Int) :
    (-w-w-w,-i+i+i,j-j+j,k+k-k) = (w-4*w,i,j,k) := by
  simp only [Prod.mk.injEq]
  omega

-- Cross-trace second moment, dot = x*y - T(AB).
theorem separate (x y dot c s : Int) :
    (1-3*c)*x*y+s*c*dot =
      (1-3*c+s*c)*x*y-s*c*(x*y-dot) := by poly

-- Same-trace second moment.
theorem combined (x y z c s : Int) :
    (1-3*c)*z+s*c*(z-4*x*y) =
      (1-3*c+s*c)*z-4*s*c*x*y := by poly

theorem oddHaar (x : Int) (h : x = -x) : x=0 := by omega
#print axioms triangular
#print axioms noLeak
#print axioms ward
#print axioms kernelCount
#print axioms lagrange
#print axioms contract
#print axioms separate
#print axioms combined
#print axioms oddHaar
end Color188
