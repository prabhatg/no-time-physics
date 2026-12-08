import Lean

namespace Polarization

-- u = plus*cos(2α), v = cross*sin(2α), s = breathing, in common
-- integer response units; the orthogonal arm reverses u and v.
theorem orthogonal_sums (u v s : Int) :
    (s + u + v) + (s - u - v) = 2*s ∧
    (s + u + v) - (s - u - v) = 2*(u + v) := by
  constructor <;> omega

end Polarization
#print axioms Polarization.orthogonal_sums
