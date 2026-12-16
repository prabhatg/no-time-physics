import Std
namespace Joint

-- Clear denominators in common units. e represents the squared coupling.
-- From 2π G(e-4C) <= 3Ce with π>=3 and e>=8C, deduce G<=C.
theorem ceiling (G C e : Int) (g : 0 ≤ G) (q : 0 < e)
    (small : 8*C ≤ e) (tensor : G*(2*(e-4*C)) ≤ C*e) :
    G ≤ C := by
  have h := Int.mul_le_mul_of_nonneg_left (show e ≤ 2*(e-4*C) by omega) g
  have k := Int.le_trans h tensor
  exact Int.le_of_mul_le_mul_right k q

-- t = 32aE expressed in units of b, r = 64 a^3 E in contact units.
theorem observable (G C e b t r : Int) (g : 0 ≤ G) (c : 0 ≤ C)
    (q : 0 < e) (small : 8*C ≤ e) (tensor : G*(2*(e-4*C)) ≤ C*e)
    (u : 0 < b) (early : t ≤ 2*b) (line : (3*b-t)*C ≤ b*r) : G ≤ r := by
  have lo := Int.mul_le_mul_of_nonneg_right (show b ≤ 3*b-t by omega) c
  have hi := Int.le_of_mul_le_mul_left (Int.le_trans lo line) u
  exact Int.le_trans (ceiling G C e g q small tensor) hi

-- Either the gravitational response or the charge must shrink.
theorem eitherScale (G C e b t r : Int) (g : 0 ≤ G) (c : 0 ≤ C)
    (q : 0 < e) (tensor : G*(2*(e-4*C)) ≤ C*e)
    (u : 0 < b) (early : t ≤ 2*b) (line : (3*b-t)*C ≤ b*r) :
    G ≤ r ∨ e < 8*r := by
  by_cases s : 8*C ≤ e
  · exact Or.inl (observable G C e b t r g c q s tensor u early line)
  · have lo := Int.mul_le_mul_of_nonneg_right (show b ≤ 3*b-t by omega) c
    have hi := Int.le_of_mul_le_mul_left (Int.le_trans lo line) u
    omega

#print axioms ceiling
#print axioms observable
#print axioms eitherScale

-- b is one, q is soft e^2, w is aE and u is the switching loss,
-- all on the same positive grid. The two inputs are consequences of
-- exp(x) >= 1+x and -log(1-y) >= y.
theorem band (q w u b : Int) (unit : 0 < b) (charge : 0 < q)
    (early : 16*w ≤ b) (switch : 3*u ≤ 32*w)
    (loss : q*b ≤ u*(32*b+q)) : q ≤ 1024*w := by
  have h := Int.mul_le_mul_of_nonneg_right switch (show 0 ≤ 32*b+q by omega)
  have k := Int.mul_le_mul_of_nonneg_left early (show q ≥ 0 by omega)
  rw [Int.mul_assoc, Int.mul_assoc, Int.mul_add w, show w*(32*b) = 32*(w*b) by rw [Int.mul_left_comm]] at h
  rw [Int.mul_left_comm, Int.mul_comm q w] at k
  have p : q*b ≤ (1024*w)*b := by
    rw [Int.mul_assoc]
    omega
  exact Int.le_of_mul_le_mul_right p unit
#print axioms band
end Joint
