import Lean

namespace Law0070

theorem positive_ray_null (energy angular : Int) (null : energy = 6 * angular) :
    3 * energy - 18 * angular = 0 := by omega

theorem negative_ray_null (energy angular : Int) (null : energy = -6 * angular) :
    3 * energy + 18 * angular = 0 := by omega

theorem nonzero_reciprocal_with_shared_offset (energy angular bias : Int) (signal : angular ≠ 0) :
    (3 * energy - 18 * angular + bias) - (3 * energy + 18 * angular + bias) ≠ 0 := by
  omega

end Law0070
