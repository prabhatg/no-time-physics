import Mathlib
namespace L416

theorem isolatedInverse {n : Type} [Fintype n] [DecidableEq n]
    (Y B : Matrix n n ℝ) (e v : n → ℝ) (h : B * Y = 1)
    (row : Y.mulVec v = e) : B.mulVec e = v := by
  rw [← row, Matrix.mulVec_mulVec, h, Matrix.one_mulVec]

theorem isolatedProduct (h k a b s : ℝ) (hh : h = s*a)
    (hk : s*k = b) : h*k=a*b := by rw [hh, ← hk]; ring

theorem endpoint (u L : ℝ) (h : 1 ≤ u) (k : u ≤ L) :
    u^2+L ≤ (1+L)*u := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr k)]

theorem kantorovich (a b L : ℝ) (h : a+L*b ≤ 1+L)
    (p : 0 ≤ a+L*b) : 4*L*(a*b-1) ≤ (L-1)^2 := by
  have h2 : (a+L*b)^2 ≤ (1+L)^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 1+L+(a+L*b) by linarith)]
  nlinarith [sq_nonneg (a-L*b)]

theorem finiteRow (di dj dk heavy a b : ℝ)
    (u : a=heavy^2*di*dk) (v : b=heavy^2*dj*dk) : di*b=dj*a := by
  rw [u,v]; ring

theorem isolatedWeight (p c : ℝ) :
    (1-c*p)*(1-p+c*p)-(1-p)=c*(1-c)*p^2 := by ring

theorem area (a b c d x y : ℝ) :
    (a*x*d*y-b*y*c*x)^2=(a*d-b*c)^2*x^2*y^2 := by ring

theorem shear (u a b c d : ℝ) :
    (u*a+c)*d-(u*b+d)*c = u*(a*d-b*c) := by ring

theorem ellipseGate (j p r w : ℝ) (h : 8*j^2=p^2*r*w)
    (bound : 8*j^2 < p^2*r*w) : False := by linarith

theorem projection (c a b x y z : ℝ) :
    (x*(a*b)+y*(a*c)+z*(b*c)) - a*(x*(a+b)+y*(a+c)+z*(b+c)) +
    a^2*(x+y+z) = z*(b-a)*(c-a) := by ring

theorem splitSlope (e g a b m n : ℝ) :
    (e*a*m-g*b*n)-(e*a*m-g*a*n) = g*(a-b)*n := by ring

theorem gainControl (c : ℝ) :
    (1/2-c)*(1/2)=(1-2*c)/4 := by ring
end L416
#print axioms L416.isolatedInverse
#print axioms L416.isolatedProduct
#print axioms L416.endpoint
#print axioms L416.kantorovich
#print axioms L416.finiteRow
#print axioms L416.isolatedWeight
#print axioms L416.area
#print axioms L416.shear
#print axioms L416.ellipseGate
#print axioms L416.projection
#print axioms L416.splitSlope
#print axioms L416.gainControl
