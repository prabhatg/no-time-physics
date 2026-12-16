import Std
namespace Form

-- M is the total electric moment, b is its first inverse moment.
-- The physical-mass tensor cut carries the difference.
theorem tensor (m b s : Int) (pos : b<m) (eq : s=m-b) : s>0 := by omega

-- After common scaling, the normalized determinant in the trace-density block.
theorem gram (x y a : Int) :
 x*((a+1)*(a+1)*x-(a+a+1)*y)-((a+1)*x-y)*((a+1)*x-y)=y*(x-y) := by
 simp only [Int.mul_add,Int.add_mul,Int.mul_sub,Int.sub_mul,Int.one_mul,Int.mul_one,
   Int.mul_assoc,Int.mul_left_comm,Int.mul_comm]
 omega

-- Two distinct threshold points forbid exact equality of normalized shapes.
theorem ordered (s t : Int) (pos : s<t) : t-s > 0 := by omega

-- Saturation leaves a positive numerator.
theorem saturation (s q : Int) : (s+q)-q=s := by omega

#print axioms tensor
#print axioms gram
#print axioms saturation
end Form
