import Std
namespace Check161
set_option maxHeartbeats 4000000
def prod (r s u v : Int) := (r*u-s*v, r*v+s*u-s*v)
def norm (x y : Int) := x*x-x*y+y*y
def dot (xs ys : List Int) : Int := ((xs.zipWith (· * ·) ys).sum)
theorem point012 : dot [-1288180, 300266, 900798, 1201064, 600532, 1351197, 300266, 600532, -1651463, 150133, -1351197, -1050931] [3, 0, 3, 3, 3, -3, 0, 3, -3, 0, -3, 1] = 9947696 ∧ dot [-1288180, 300266, 900798, 1201064, 600532, 1351197, 300266, 600532, -1651463, 150133, -1351197, -1050931] [0, 3, 0, 0, 0, -3, 3, 0, -3, 3, -3, 0] = 7206384 ∧ norm (9947696) (7206384) ≠ 0 := by decide +kernel
#print axioms point012
theorem term012_01_0 : prod (3) (0) (3) (0) = (9,0) ∧ prod (3) (0) (0) (3) = (0,9) ∧ prod (3) (0) (3) (0) = (9,0) ∧ prod (3) (0) (3) (0) = (9,0) ∧ prod (3) (0) (3) (0) = (9,0) ∧ prod (3) (0) (-3) (-3) = (-9,-9) := by decide +kernel
#print axioms term012_01_0
theorem term012_01_6 : prod (3) (0) (0) (3) = (0,9) ∧ prod (3) (0) (3) (0) = (9,0) ∧ prod (3) (0) (-3) (-3) = (-9,-9) ∧ prod (3) (0) (0) (3) = (0,9) ∧ prod (3) (0) (-3) (-3) = (-9,-9) ∧ prod (3) (0) (1) (0) = (3,0) := by decide +kernel
#print axioms term012_01_6
theorem term012_02_0 : prod (3) (3) (3) (0) = (9,9) ∧ prod (3) (3) (0) (3) = (-9,0) ∧ prod (3) (3) (3) (0) = (9,9) ∧ prod (3) (3) (3) (0) = (9,9) ∧ prod (3) (3) (3) (0) = (9,9) ∧ prod (3) (3) (-3) (-3) = (0,-9) := by decide +kernel
#print axioms term012_02_0
theorem term012_02_6 : prod (3) (3) (0) (3) = (-9,0) ∧ prod (3) (3) (3) (0) = (9,9) ∧ prod (3) (3) (-3) (-3) = (0,-9) ∧ prod (3) (3) (0) (3) = (-9,0) ∧ prod (3) (3) (-3) (-3) = (0,-9) ∧ prod (3) (3) (1) (0) = (3,3) := by decide +kernel
#print axioms term012_02_6
theorem term012_12_0 : prod (3) (3) (3) (0) = (9,9) ∧ prod (3) (3) (0) (3) = (-9,0) ∧ prod (3) (3) (3) (0) = (9,9) ∧ prod (3) (3) (3) (0) = (9,9) ∧ prod (3) (3) (3) (0) = (9,9) ∧ prod (3) (3) (-3) (-3) = (0,-9) := by decide +kernel
#print axioms term012_12_0
theorem term012_12_6 : prod (3) (3) (0) (3) = (-9,0) ∧ prod (3) (3) (3) (0) = (9,9) ∧ prod (3) (3) (-3) (-3) = (0,-9) ∧ prod (3) (3) (0) (3) = (-9,0) ∧ prod (3) (3) (-3) (-3) = (0,-9) ∧ prod (3) (3) (1) (0) = (3,3) := by decide +kernel
#print axioms term012_12_6
theorem quad012 : norm (3) (0) ≠ 0 ∧ norm (3) (3) ≠ 0 ∧ norm (3) (3) ≠ 0 ∧ norm (9) (6) ≠ 0 := by decide +kernel
#print axioms quad012
theorem point013 : dot [-1288180, 300266, 900798, 1201064, 600532, 1351197, 300266, 600532, -1651463, 150133, -1351197, -1050931] [3, -3, 3, 3, 3, 0, -3, 3, 0, -3, 0, 1] = 2741312 ∧ dot [-1288180, 300266, 900798, 1201064, 600532, 1351197, 300266, 600532, -1651463, 150133, -1351197, -1050931] [0, -3, 0, 0, 0, 3, -3, 0, 3, -3, 3, 0] = -7206384 ∧ norm (2741312) (-7206384) ≠ 0 := by decide +kernel
#print axioms point013
theorem term013_01_0 : prod (-3) (0) (3) (0) = (-9,0) ∧ prod (-3) (0) (-3) (-3) = (9,9) ∧ prod (-3) (0) (3) (0) = (-9,0) ∧ prod (-3) (0) (3) (0) = (-9,0) ∧ prod (-3) (0) (3) (0) = (-9,0) ∧ prod (-3) (0) (0) (3) = (0,-9) := by decide +kernel
#print axioms term013_01_0
theorem term013_01_6 : prod (-3) (0) (-3) (-3) = (9,9) ∧ prod (-3) (0) (3) (0) = (-9,0) ∧ prod (-3) (0) (0) (3) = (0,-9) ∧ prod (-3) (0) (-3) (-3) = (9,9) ∧ prod (-3) (0) (0) (3) = (0,-9) ∧ prod (-3) (0) (1) (0) = (-3,0) := by decide +kernel
#print axioms term013_01_6
theorem term013_03_0 : prod (0) (3) (3) (0) = (0,9) ∧ prod (0) (3) (-3) (-3) = (9,0) ∧ prod (0) (3) (3) (0) = (0,9) ∧ prod (0) (3) (3) (0) = (0,9) ∧ prod (0) (3) (3) (0) = (0,9) ∧ prod (0) (3) (0) (3) = (-9,-9) := by decide +kernel
#print axioms term013_03_0
theorem term013_03_6 : prod (0) (3) (-3) (-3) = (9,0) ∧ prod (0) (3) (3) (0) = (0,9) ∧ prod (0) (3) (0) (3) = (-9,-9) ∧ prod (0) (3) (-3) (-3) = (9,0) ∧ prod (0) (3) (0) (3) = (-9,-9) ∧ prod (0) (3) (1) (0) = (0,3) := by decide +kernel
#print axioms term013_03_6
theorem term013_13_0 : prod (0) (-3) (3) (0) = (0,-9) ∧ prod (0) (-3) (-3) (-3) = (-9,0) ∧ prod (0) (-3) (3) (0) = (0,-9) ∧ prod (0) (-3) (3) (0) = (0,-9) ∧ prod (0) (-3) (3) (0) = (0,-9) ∧ prod (0) (-3) (0) (3) = (9,9) := by decide +kernel
#print axioms term013_13_0
theorem term013_13_6 : prod (0) (-3) (-3) (-3) = (-9,0) ∧ prod (0) (-3) (3) (0) = (0,-9) ∧ prod (0) (-3) (0) (3) = (9,9) ∧ prod (0) (-3) (-3) (-3) = (-9,0) ∧ prod (0) (-3) (0) (3) = (9,9) ∧ prod (0) (-3) (1) (0) = (0,-3) := by decide +kernel
#print axioms term013_13_6
theorem quad013 : norm (-3) (0) ≠ 0 ∧ norm (0) (3) ≠ 0 ∧ norm (0) (-3) ≠ 0 ∧ norm (-3) (0) ≠ 0 := by decide +kernel
#print axioms quad013
theorem point023 : dot [-1288180, 300266, 900798, 1201064, 600532, 1351197, 300266, 600532, -1651463, 150133, -1351197, -1050931] [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 1] = 2290913 ∧ dot [-1288180, 300266, 900798, 1201064, 600532, 1351197, 300266, 600532, -1651463, 150133, -1351197, -1050931] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] = 0 ∧ norm (2290913) (0) ≠ 0 := by decide +kernel
#print axioms point023
theorem term023_02_0 : prod (-3) (-3) (3) (0) = (-9,-9) ∧ prod (-3) (-3) (3) (0) = (-9,-9) ∧ prod (-3) (-3) (3) (0) = (-9,-9) ∧ prod (-3) (-3) (3) (0) = (-9,-9) ∧ prod (-3) (-3) (3) (0) = (-9,-9) ∧ prod (-3) (-3) (3) (0) = (-9,-9) := by decide +kernel
#print axioms term023_02_0
theorem term023_02_6 : prod (-3) (-3) (3) (0) = (-9,-9) ∧ prod (-3) (-3) (3) (0) = (-9,-9) ∧ prod (-3) (-3) (3) (0) = (-9,-9) ∧ prod (-3) (-3) (3) (0) = (-9,-9) ∧ prod (-3) (-3) (3) (0) = (-9,-9) ∧ prod (-3) (-3) (1) (0) = (-3,-3) := by decide +kernel
#print axioms term023_02_6
theorem term023_03_0 : prod (0) (-3) (3) (0) = (0,-9) ∧ prod (0) (-3) (3) (0) = (0,-9) ∧ prod (0) (-3) (3) (0) = (0,-9) ∧ prod (0) (-3) (3) (0) = (0,-9) ∧ prod (0) (-3) (3) (0) = (0,-9) ∧ prod (0) (-3) (3) (0) = (0,-9) := by decide +kernel
#print axioms term023_03_0
theorem term023_03_6 : prod (0) (-3) (3) (0) = (0,-9) ∧ prod (0) (-3) (3) (0) = (0,-9) ∧ prod (0) (-3) (3) (0) = (0,-9) ∧ prod (0) (-3) (3) (0) = (0,-9) ∧ prod (0) (-3) (3) (0) = (0,-9) ∧ prod (0) (-3) (1) (0) = (0,-3) := by decide +kernel
#print axioms term023_03_6
theorem term023_23_0 : prod (-3) (0) (3) (0) = (-9,0) ∧ prod (-3) (0) (3) (0) = (-9,0) ∧ prod (-3) (0) (3) (0) = (-9,0) ∧ prod (-3) (0) (3) (0) = (-9,0) ∧ prod (-3) (0) (3) (0) = (-9,0) ∧ prod (-3) (0) (3) (0) = (-9,0) := by decide +kernel
#print axioms term023_23_0
theorem term023_23_6 : prod (-3) (0) (3) (0) = (-9,0) ∧ prod (-3) (0) (3) (0) = (-9,0) ∧ prod (-3) (0) (3) (0) = (-9,0) ∧ prod (-3) (0) (3) (0) = (-9,0) ∧ prod (-3) (0) (3) (0) = (-9,0) ∧ prod (-3) (0) (1) (0) = (-3,0) := by decide +kernel
#print axioms term023_23_6
theorem quad023 : norm (-3) (-3) ≠ 0 ∧ norm (0) (-3) ≠ 0 ∧ norm (-3) (0) ≠ 0 ∧ norm (-6) (-6) ≠ 0 := by decide +kernel
#print axioms quad023
theorem point123 : dot [-1288180, 300266, 900798, 1201064, 600532, 1351197, 300266, 600532, -1651463, 150133, -1351197, -1050931] [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] = -1288180 ∧ dot [-1288180, 300266, 900798, 1201064, 600532, 1351197, 300266, 600532, -1651463, 150133, -1351197, -1050931] [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] = 0 ∧ norm (-1288180) (0) ≠ 0 := by decide +kernel
#print axioms point123
theorem term123_12_0 : prod (-9) (-9) (1) (0) = (-9,-9) ∧ prod (-9) (-9) (0) (0) = (0,0) ∧ prod (-9) (-9) (0) (0) = (0,0) ∧ prod (-9) (-9) (0) (0) = (0,0) ∧ prod (-9) (-9) (0) (0) = (0,0) ∧ prod (-9) (-9) (0) (0) = (0,0) := by decide +kernel
#print axioms term123_12_0
theorem term123_12_6 : prod (-9) (-9) (0) (0) = (0,0) ∧ prod (-9) (-9) (0) (0) = (0,0) ∧ prod (-9) (-9) (0) (0) = (0,0) ∧ prod (-9) (-9) (0) (0) = (0,0) ∧ prod (-9) (-9) (0) (0) = (0,0) ∧ prod (-9) (-9) (0) (0) = (0,0) := by decide +kernel
#print axioms term123_12_6
theorem term123_13_0 : prod (0) (9) (1) (0) = (0,9) ∧ prod (0) (9) (0) (0) = (0,0) ∧ prod (0) (9) (0) (0) = (0,0) ∧ prod (0) (9) (0) (0) = (0,0) ∧ prod (0) (9) (0) (0) = (0,0) ∧ prod (0) (9) (0) (0) = (0,0) := by decide +kernel
#print axioms term123_13_0
theorem term123_13_6 : prod (0) (9) (0) (0) = (0,0) ∧ prod (0) (9) (0) (0) = (0,0) ∧ prod (0) (9) (0) (0) = (0,0) ∧ prod (0) (9) (0) (0) = (0,0) ∧ prod (0) (9) (0) (0) = (0,0) ∧ prod (0) (9) (0) (0) = (0,0) := by decide +kernel
#print axioms term123_13_6
theorem term123_23_0 : prod (9) (0) (1) (0) = (9,0) ∧ prod (9) (0) (0) (0) = (0,0) ∧ prod (9) (0) (0) (0) = (0,0) ∧ prod (9) (0) (0) (0) = (0,0) ∧ prod (9) (0) (0) (0) = (0,0) ∧ prod (9) (0) (0) (0) = (0,0) := by decide +kernel
#print axioms term123_23_0
theorem term123_23_6 : prod (9) (0) (0) (0) = (0,0) ∧ prod (9) (0) (0) (0) = (0,0) ∧ prod (9) (0) (0) (0) = (0,0) ∧ prod (9) (0) (0) (0) = (0,0) ∧ prod (9) (0) (0) (0) = (0,0) ∧ prod (9) (0) (0) (0) = (0,0) := by decide +kernel
#print axioms term123_23_6
theorem quad123 : norm (-9) (-9) ≠ 0 ∧ norm (0) (9) ≠ 0 ∧ norm (9) (0) ≠ 0 ∧ norm (0) (0) = 0 := by decide +kernel
#print axioms quad123
end Check161
