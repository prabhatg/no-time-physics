-- Integer consequences after clearing denominators in the invariant rows.
namespace Chart
theorem invariantElimination (p a c n : Int)
    (u : 24*p + 37*(a-c) - 18*n = 0)
    (v : 296*p + 273*(a-c) - 222*n = 0)
    (w : a+c = 0) :
    a = 0 ∧ c = 0 ∧ 3*n = 4*p := by omega
theorem reverse (p a c n : Int) (h : a = 0 ∧ c = 0 ∧ 3*n = 4*p) :
    24*p + 37*(a-c) - 18*n = 0 ∧
    296*p + 273*(a-c) - 222*n = 0 ∧ a+c=0 := by omega
theorem eliminateCokernel (u v k : Int)
    (h : 3*u+v=0) (j : u+2*k=0) :
    v-6*k=0 := by omega
#print axioms invariantElimination
#print axioms reverse
#print axioms eliminateCokernel
end Chart
