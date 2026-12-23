import Mathlib
namespace L445

theorem radius (a h x m : ℝ) : a+h+2*x*(m-h)=a+2*x*m+(1-2*x)*h := by ring
theorem weight (w r t : ℝ) (hw : 0<w) (hr : 0<r) (ht : 0<t) :
    0 < w/(r*t^3) := by positivity
theorem square (a b p : ℝ) :
    p*a^2+(1-p)*b^2-(p*a+(1-p)*b)^2=p*(1-p)*(a-b)^2 := by ring
theorem strictLoss (p q a b h : ℝ) (hp : 0<p) (hq : 0<q) (hab : a≠b) :
    0 < p*(a+h)^2+q*(b+h)^2 := by
  by_cases hx : a+h=0
  · have hy : b+h≠0 := by intro he; apply hab; linarith
    rw [hx]
    simpa using (show 0 < q*(b+h)^2 by positivity)
  · exact add_pos_of_pos_of_nonneg (by positivity) (by positivity)
theorem narrow (K T x D : ℝ) (ht : 0<T) (hx : 0<x)
    (hd : D<0) (he : T=K+2*x*D) : 1 < K/T := by
  apply (lt_div_iff₀ ht).mpr
  nlinarith [mul_neg_of_pos_of_neg hx hd]
theorem slope (K T x D : ℝ) (ht : 0<T) (hx : 0<x)
    (hc : K/T ≤ 1) (he : T=K+2*x*D) (hd : D ≤ 0) : D=0 := by
  have h := (div_le_iff₀ ht).mp hc
  by_contra hne
  nlinarith [mul_neg_of_pos_of_neg hx (lt_of_le_of_ne hd hne)]
theorem roots (t x d : ℝ) (h : t^4=1+d^2*x^2) :
    (t^2+d*x)*(t^2-d*x)=1 := by nlinarith
theorem waves (m z d : ℝ) (hm : m≠0) (hz : z≠0) :
    (1-(m-2*d/z)/m)*z=(m+2*d)/m-1 := by
  field_simp
  <;> ring
theorem charge (K D x : ℝ) : K^2+2*x*K*D=K*(K+2*x*D) := by ring
theorem eta (a b s : ℝ) :
    2*((1+s*a)-(1+s*b))=2*s*(a-b) := by ring
theorem universal (a b s : ℝ) (h : a=b) :
    2*s*(a-b)/(2+s*(a+b))=0 := by rw [h]; simp
theorem reciprocal (a b k : ℝ) : a*(b*k)=b*(a*k) := by ring
theorem ambiguity (e k : ℝ) : (1-e*k)^2=1-2*e*k+e^2*k^2 := by ring
theorem cut (x b : ℝ) (h : x≥64/1000) (hb : |b| ≤ 5/1000) :
    x/2+b≥27/1000 := by linarith [(abs_le.mp hb).1]
end L445
#print axioms L445.radius
#print axioms L445.weight
#print axioms L445.square
#print axioms L445.strictLoss
#print axioms L445.narrow
#print axioms L445.slope
#print axioms L445.roots
#print axioms L445.waves
#print axioms L445.charge
#print axioms L445.eta
#print axioms L445.universal
#print axioms L445.reciprocal
#print axioms L445.ambiguity
#print axioms L445.cut
