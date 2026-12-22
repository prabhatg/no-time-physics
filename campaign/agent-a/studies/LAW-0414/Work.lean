import Mathlib

namespace L414
open Matrix

theorem sameCone (t x y z : ℝ) :
    0 < t ∧ x^2+y^2+z^2 ≤ t^2 ↔
    0 < t ∧ (-x)^2+(-y)^2+(-z)^2 ≤ t^2 := by simp

theorem oppositeSpin (x y z a b c : ℝ) :
    x*(-a)+y*(-b)+z*(-c) = -(x*a+y*b+z*c) := by ring

theorem unidentifiable (score : ℝ) (h : score = -score) :
    score = 0 := by linarith

variable {n : Type} [Fintype n] [DecidableEq n]

-- Two frame maps, their inverses, and two gain matrices.
theorem determinant (L Li R Ri U D : Matrix n n ℂ)
    (hl : L * Li = 1) (hr : Ri * R = 1) :
    ((L * U * Ri) * (R * D * Li)).det = U.det * D.det := by
  have h1 : L.det * Li.det = 1 := by rw [← det_mul, hl, det_one]
  have h2 : Ri.det * R.det = 1 := by rw [← det_mul, hr, det_one]
  simp only [det_mul]
  calc
    _ = U.det * D.det * (L.det*Li.det) * (Ri.det*R.det) := by ring
    _ = _ := by rw [h1,h2]; ring

omit [DecidableEq n] in
theorem reverse (L R : Matrix n n ℂ) :
    (Lᴴ * R)ᴴ = Rᴴ * L := by simp

-- The two linear trace constraints force the imaginary diagonal onto a line.
theorem line (u c t x y z : ℝ)
    (h : u*x+c*y+t*z=0) (k : c*t*x+u*t*y+u*c*z=0) :
    c*(t^2-u^2)*x = -u*(t^2-c^2)*y ∧
    c*(t^2-u^2)*z = -t*(c^2-u^2)*y := by
  constructor
  · linear_combination t*k - u*c*h
  · linear_combination c*t*h - u*k

theorem productImag (a b c x y z : ℝ) :
    (a*b-x*y)*z+(a*y+b*x)*c =
    x*b*c+y*a*c+z*a*b-x*y*z := by ring

-- det(A+eB) and det(B+eA) have reversed coefficients.
theorem leakage (a b c d e : ℂ) :
    (a+b*e+c*e^2+d*e^3)*(d+c*e+b*e^2+a*e^3) =
    a*d+(a*c+b*d)*e+(a*b+b*c+c*d)*e^2+
    (a^2+b^2+c^2+d^2)*e^3+(a*b+b*c+c*d)*e^4+
    (a*c+b*d)*e^5+a*d*e^6 := by ring

#print axioms sameCone
#print axioms oppositeSpin
#print axioms unidentifiable
#print axioms determinant
#print axioms reverse
#print axioms line
#print axioms productImag
#print axioms leakage
end L414

namespace L414Triangle
-- Divide x,y,c by x+y. Assume x>=y by exchanging labels.
def coeff (n : ℕ) (x y c : ℝ) :=
  1 - x^n - y^n - ((2:ℝ)^n-2)*c^n

theorem base (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (h : x+y=1)
    (n : ℕ) : 1-x^(n+3)-y^(n+3) ≤ ((n:ℝ)+3)*x*y := by
  have ax : x ≤ 1 := by linarith
  have ay : y ≤ 1 := by linarith
  have e : 1-x^3-y^3 = 3*x*y := by rw [show y = 1-x by linarith]; ring
  induction n with
  | zero => norm_num; linarith
  | succ n ih =>
    have f : x^(n+2)+y^(n+2) ≤ 1 := by
      have a := pow_le_pow_of_le_one hx ax (show 1 ≤ n+2 by omega)
      have b := pow_le_pow_of_le_one hy ay (show 1 ≤ n+2 by omega)
      rw [pow_one] at a b
      linarith
    have g : 1-x^(n+1+3)-y^(n+1+3) =
        1-x^(n+3)-y^(n+3)+x*y*(x^(n+2)+y^(n+2)) := by
      rw [show n+1+3=n+2+2 by omega, show n+3=n+2+1 by omega]
      simp only [pow_add, pow_one]
      linear_combination -(x^(n+2)*x+y^(n+2)*y)*h
    rw [g]
    push_cast
    linarith [mul_le_mul_of_nonneg_left f (mul_nonneg hx hy)]

theorem coefficient (x y c : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (h : x+y=1)
    (hxy : y ≤ x) (hc : 2*c ≤ y) (hl : -1 ≤ 2*c)
    (n : ℕ) : 21 * coeff (n+4) x y c ≤ 8*((n:ℝ)+4)*coeff 3 x y c := by
  have e : 1-x^3-y^3 = 3*x*y := by rw [show y = 1-x by linarith]; ring
  have b := base x y hx hy h (n+1)
  push_cast at b
  rw [show n+1+3=n+4 by omega] at b
  have p : 0 ≤ (2:ℝ)^(n+4)-2 := by
    have m := pow_le_pow_right₀ (show (1:ℝ) ≤ 2 by norm_num) (show 1 ≤ n+4 by omega)
    norm_num at m
    linarith
  unfold coeff
  rw [e]
  by_cases hc0 : 0 ≤ c
  · have v : (2*c)^3 ≤ x*y*(1/2) := by
      calc
        _ ≤ y^3 := pow_le_pow_left₀ (by positivity) hc 3
        _ ≤ x*y*(1/2) := by
          have t : y ≤ 1/2 := by linarith
          nlinarith [mul_le_mul_of_nonneg_right hxy (sq_nonneg y),
            mul_le_mul_of_nonneg_left t (mul_nonneg hx hy)]
    have l := mul_le_mul_of_nonneg_left v (show 0 ≤ (n:ℝ)+4 by positivity)
    linarith [mul_nonneg p (pow_nonneg hc0 (n+4))]
  · have j : |2*c| ≤ 1 := abs_le.mpr ⟨hl, by linarith⟩
    have k := pow_le_pow_of_le_one (abs_nonneg _) j (show 3 ≤ n+4 by omega)
    rw [abs_of_neg (show 2*c<0 by linarith)] at k
    have w : -(((2:ℝ)^(n+4)-2)*c^(n+4)) ≤ (-2*c)^3 := by
      calc
        _ ≤ ((2:ℝ)^(n+4)-2)*|c|^(n+4) := by
          rw [← abs_pow]; have eq := abs_mul ((2:ℝ)^(n+4)-2) (c^(n+4)); rw [abs_of_nonneg p] at eq; rw [← eq]
          exact neg_le_abs _
        _ ≤ (2:ℝ)^(n+4)*|c|^(n+4) :=
          mul_le_mul_of_nonneg_right (by linarith) (by positivity)
        _ ≤ _ := by rw [← mul_pow, abs_of_neg (by linarith : c < 0)]; convert k using 2 <;> ring
    have u : 0 ≤ ((n:ℝ)+4)*x*y := by positivity
    have r : 0 ≤ (n:ℝ)*(-c)^3 := by have : 0 < -c := (by linarith); positivity
    linarith [show 0 ≤ (-c)^3 by have : 0 < -c := (by linarith); positivity]

-- Cubic-normalized derivative coefficient for order n+5 after cancelling n!.
theorem tail (n : ℕ) (A B : ℝ) (hb : 0 ≤ B)
    (h : 21*A ≤ 8*((n:ℝ)+5)*B) :
    6*A ≤ (4/21)*B*((n:ℝ)+3)*(n+4)*(n+5) := by
  have u : (12:ℝ) ≤ ((n:ℝ)+3)*(n+4) := by nlinarith
  linarith [mul_le_mul_of_nonneg_right u (show 0 ≤ B*((n:ℝ)+5) by positivity)]

theorem finiteTail (N : ℕ) (a b : ℕ → ℝ)
    (h : ∀ i, a i ≤ (4/21) * b i) :
    ∑ i ∈ Finset.range N, a i ≤ (4/21) * ∑ i ∈ Finset.range N, b i := by
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum (fun i _ => h i)

theorem tighter (q h : ℝ) (a : h ≤ 1) (b : 2*h ≤ q+1) :
    3*h - (6/5)*q ≤ 9/5 := by linarith

#print axioms base
#print axioms coefficient
#print axioms tail
#print axioms finiteTail
#print axioms tighter
end L414Triangle

namespace L414Triangle
theorem fourth (x y c : ℝ) (hy : 0 ≤ y) (h : x+y=1)
    (hxy : y ≤ x) (hc : 2*c ≤ y) :
    3 * coeff 4 x y c ≤ 4 * coeff 3 x y c := by
  have a : y ≤ 2*x^2 := by nlinarith [sq_nonneg (x-1/2)]
  have b : (2*c)^3 ≤ y^3 := by
    by_cases h0 : 0 ≤ c
    · exact pow_le_pow_left₀ (by positivity) hc 3
    · have hh : 0 ≤ (-2*c)^3 := by
        have : 0 ≤ -2*c := by linarith
        positivity
      linarith [pow_nonneg hy 3]
  have c1 : 8*c^3 ≤ 2*(x*y)^2 := by
    linarith [mul_le_mul_of_nonneg_right a (sq_nonneg y)]
  have c2 : coeff 4 x y c = 4*x*y-2*(x*y)^2-14*c^4 := by
    unfold coeff
    rw [show y = 1-x by linarith]
    ring
  have c3 : coeff 3 x y c = 3*x*y-6*c^3 := by
    unfold coeff
    rw [show y = 1-x by linarith]
    ring
  rw [c2,c3]
  linarith [sq_nonneg (c^2)]
#print axioms fourth
end L414Triangle
