import Std

-- Add the unnormalised real or imaginary quadrature in each contact sector.
-- Integer weights represent common-denominator probabilities and quadratures.
theorem projectedUniformQuadrature (a b z : Int) :
    a*z + b*z = (a+b)*z := (Int.add_mul a b z).symm
