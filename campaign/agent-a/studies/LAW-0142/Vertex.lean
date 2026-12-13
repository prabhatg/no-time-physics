import Std
open Std.Internal
namespace Vertex
set_option maxHeartbeats 4000000
def mixed (k z x y : Int) := 2*(x*y)-k*z
theorem littleWeight (a b c d : Nat) (h : a≥2) (i : b≥2)
    (j : c≥1) (l : a+b+c+d≤4) : False := by omega
theorem saturated (a b c : Nat) (h : a≥2) (i : b≥2)
    (j : a+b+c=4) : a=2 ∧ b=2 ∧ c=0 := by omega
theorem kernelDim (n : Nat) (h : n+18=20) : n=2 := by omega
theorem offdiag (x y a d : Int) (p : x≠0) (q : y≠0)
    (j : a*x=0) (l : d*y=0) : a=0 ∧ d=0 := by
  constructor
  · exact (Int.mul_eq_zero.mp j).resolve_right p
  · exact (Int.mul_eq_zero.mp l).resolve_right q
theorem epsilon (a b c : Int) (h : a=b) (q : a+b=c) : c=2*a := by omega
theorem minors (k z x y : Int) (h : k+x+y+z=0) :
    (k+x)*(k+y)+x*y=mixed k z x y := by
  unfold mixed
  have q := congrArg (fun w : Int => k*w) h
  dsimp at q
  simp only [Int.add_mul, Int.mul_add,Int.mul_zero,Int.mul_comm] at q ⊢
  omega
theorem soft (x y : Int) : mixed 0 0 x y=2*(x*y) := by simp [mixed]
theorem relation (a b : Int) (h : 8*b= -2*(2*a)) : a+2*b=0 := by omega
theorem traceOnly (x y d : Int) : (x+d)+(y-d)=x+y := by omega
theorem factor (v : Int) :
    mixed 3 4 (-v) (v-7)= -2*((v-1)*(v-6)) := by
  unfold mixed
  simp only [Int.sub_mul,Int.mul_sub,Int.one_mul,Int.neg_mul]
  omega
theorem twoZeros (v : Int) : mixed 3 4 (-v) (v-7)=0 ↔ v=1 ∨ v=6 := by
  rw [factor, Int.mul_eq_zero,Int.mul_eq_zero]
  omega
theorem node : mixed 3 4 (-6) (-1)=0 := by decide
theorem control : mixed 3 (-6) 4 (-1)=10 := by decide
theorem odds : (10:Int)*10>9*9 ∧ (10:Int)*10+9*9=181 := by decide
theorem records (read : Int → Int → Int) (h : read 4 (-6)=read (-6) 4) :
    ¬∃ f : Int → Int, f (read 4 (-6))=mixed 3 4 (-6) (-1) ∧
        f (read (-6) 4)=mixed 3 (-6) 4 (-1) := by
  rintro ⟨f,a,b⟩
  rw [h,node] at a
  rw [control] at b
  omega
theorem countGap (a b m : Int) (h : 0<m) (p : a=100*m) (q : b=81*m) :
    a>b := by omega
#print axioms littleWeight
#print axioms saturated
#print axioms kernelDim
#print axioms offdiag
#print axioms epsilon
#print axioms minors
#print axioms soft
#print axioms relation
#print axioms traceOnly
#print axioms factor
#print axioms twoZeros
#print axioms node
#print axioms control
#print axioms odds
#print axioms records
#print axioms countGap
end Vertex
