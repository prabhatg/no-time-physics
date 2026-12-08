import Std.Tactic

def weighted3 (a b c : Int) : Int := 13*a + 4*b + 3*c

-- Covariance from the staged 4096-cycle integer stamps. The denominator is 20^2*4096^2.
theorem normalCovariance :
    (20 * weighted3 (6480*205440) (6624*207360) (6384*202752)
    - weighted3 6480 6624 6384 * weighted3 205440 207360 202752) * 1638400
    = 9207 * (20*20*4096*4096 : Int) := by decide
