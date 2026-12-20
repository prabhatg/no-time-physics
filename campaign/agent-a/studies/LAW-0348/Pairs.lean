import Mathlib

/- Real algebra and finite record checks, distinct from continuum arguments. -/
namespace L348

theorem degree (n b : ℕ) (hn : 2 ≤ n)
    (hr : n ≤ 2) (h : 2*b = b+2) : n = 2 ∧ b = 2 := by omega

theorem detPair (a b c d e f g h : ℝ) :
    (a^2+b^2+e^2+f^2)*(c^2+d^2+g^2+h^2) -
    ((a*c+b*d+e*g+f*h)^2+(b*c-a*d+f*g-e*h)^2) =
    (a*g-b*h-e*c+f*d)^2+(a*h+b*g-e*d-f*c)^2 := by ring

theorem boost (t x y z c s : ℝ) (h : c^2-s^2=1) :
    (c*t+s*x)^2-(s*t+c*x)^2-y^2-z^2 = t^2-x^2-y^2-z^2 := by
  linear_combination (t^2-x^2)*h

theorem shared (u v a b : ℝ) (h : b ≤ u*v)
    (h2 : a = u^2+v^2-2*b) : (u-v)^2 ≤ a := by nlinarith

theorem causalPrefix {α : Type} [PartialOrder α] (u x b : α) (h : u ≤ x) (k : x ≤ b) :
    u ≤ b := le_trans h k

theorem volume (k T : ℝ) : (k*T^2/8)^2/6 = k^2*T^4/384 := by ring

theorem fluctuation (m : ℝ) : m^2/6+m^3/6 = m^2/6*(1+m) := by ring

theorem nested (a b : ℝ) (h : 0 < b) :
    a^4*b^2*(2-a/b) = 2*a^4*b^2-a^5*b := by
  field_simp
  ring

theorem cap (s x : ℝ) : (s^2-x^2)^2 = (s^2-x^2)*(s+x)*(s-x) := by ring

theorem distance (s x n m : ℝ) (hs : 0 < s) (hn : 0 < n)
    (h : m*s=n*(s-x)) : 1-m/n=x/s := by
  field_simp
  nlinarith

theorem twoTips (a b c : ℝ) :
    (a+b)^2-(a-b)^2 + c^2 = 4*a*b+c^2 := by ring

theorem signedCycle (x y z : ℝ) (hx : x^2=1) (hy : y^2=1) (hz : z^2=1) :
    (x*y)*(y*z)*(z*x)=1 := by
  calc
    _ = x^2*y^2*z^2 := by ring
    _ = 1 := by rw [hx, hy, hz]; norm_num

theorem triangleFloor (m : ℝ) (hm : 0 < m) (K : ℝ)
    (h : (m/4)^3 ≤ K) : 0 < K ∧ 27/512*(m^2/6)^3 ≤ K^2 := by
  have h0 : 0 < (m/4)^3 := by positivity
  have h1 := mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ K+(m/4)^3 by linarith)
  constructor
  · linarith
  · nlinarith only [h1]

theorem colors (a b : ℝ) (h : a+b=1) (g : a*b=1/8) :
    4*2*a*b=1 ∧ 8*(a*b^2+b*a^2)=1 ∧ 16*2*a^2*b^2=1/2 := by
  have w : a*b^2+b*a^2=a*b*(a+b) := by ring
  have t : 16*2*a^2*b^2=32*(a*b)^2 := by ring
  rw [w,t,h,g]
  constructor
  · linarith
  · norm_num

theorem stress (s a : ℝ) : (s^2/30)*(4/3+5/3*(1+3*a)^2) =
    4/3*(s^2/30)+2*(s^2*(1+3*a)^2/36) := by ring

theorem current (s e : ℝ) : 10*e^2*(s^2/30)=s*(e^2*s/3) := by ring

theorem pairWard (u v : ℝ) : (u+v)*(u-v) = u^2-v^2 := by ring

theorem improvement (a b : ℝ) (h : a+b= -2/3) :
    (1+3*a)^2=(1+3*b)^2 ∧ 1+3*a= -(1+3*b) := by
  have h1 : 1+3*a= -(1+3*b) := by linarith
  exact ⟨by rw [h1]; ring, h1⟩

theorem gauge (x y z a b c : ℝ) :
    (x+a-b)+(y+b-c)+(z+c-a) = x+y+z := by ring

theorem concentration (a b : ℝ) (h : a ≤ b) (k : 0 ≤ a) :
    a^2 ≤ b^2 := by nlinarith

theorem pilot (p : ℝ) (hp : 0 < p) : 1-p/2 < 1 := by linarith

theorem actionPhase (m n : ℝ) (h : m = -n) :
    (m+n)^2=0 := by rw [h]; ring

theorem vdvz : ((1:ℝ)-1/3)/(1-1/2) = 4/3 := by norm_num

theorem spectrum {n : ℕ} (w m : Fin n → ℝ) (z : ℝ)
    (hw : ∀ i, 0 ≤ w i) (hm : ∀ i, 1 ≤ m i) (hz : 0 < z) :
    1/z ≤ 1/z + ∑ i, w i/(z+m i) := by
  apply le_add_of_nonneg_right
  apply Finset.sum_nonneg
  intro i _
  exact div_nonneg (hw i) (by linarith [hm i])

theorem infrared (z t : ℝ) (hz : 0 < z) (ht : 0 ≤ t) (hu : t ≤ 1) :
    0 ≤ z - z/(1+z*t) ∧ z - z/(1+z*t) ≤ z^2 := by
  have hp : 0 < 1+z*t := by positivity
  have he : z - z/(1+z*t) = z^2*t/(1+z*t) := by
    field_simp
    ring
  rw [he]
  constructor
  · positivity
  · rw [div_le_iff₀ hp]
    exact mul_le_mul_of_nonneg_left (by nlinarith : t ≤ 1+z*t) (sq_nonneg z)

def bd (n a b c : ℤ) := n - 2*a + 4*b - 2*c

theorem bdUpdate (n a b c i j k : ℤ) :
    bd (n+1) (a+i) (b+j) (c+k) = bd n a b c +1-2*i+4*j-2*k := by
  unfold bd
  ring

theorem bdLayers (m : ℤ) :
    bd (2*m) (m*m) 0 0 = 2*m*(1-m) := by
  unfold bd
  ring

theorem conserving (rho derivative pressure : ℝ)
    (h : pressure = -rho-derivative/3) :
    derivative + 3*(rho+pressure) = 0 := by linarith

theorem overlapRoot (A B H p u z : ℝ) (hp : p^2=A*B)
    (hu : u^2=(A-H)*(B-H)) (hz : H*z=p+u) :
    H*(H*z^2-2*p*z+A+B-H)=0 := by
  calc
    _ = (H*z-p)^2-p^2+H*(A+B-H) := by ring
    _ = 0 := by\n      rw [show H*z-p = u by linarith, hp, hu]\n      ring

end L348
#print axioms L348.degree
#print axioms L348.detPair
#print axioms L348.boost
#print axioms L348.shared
#print axioms L348.causalPrefix
#print axioms L348.volume
#print axioms L348.fluctuation
#print axioms L348.nested
#print axioms L348.cap
#print axioms L348.distance
#print axioms L348.twoTips
#print axioms L348.signedCycle
#print axioms L348.triangleFloor
#print axioms L348.colors
#print axioms L348.stress
#print axioms L348.current
#print axioms L348.pairWard
#print axioms L348.improvement
#print axioms L348.gauge
#print axioms L348.concentration
#print axioms L348.pilot
#print axioms L348.actionPhase
#print axioms L348.vdvz
#print axioms L348.spectrum
#print axioms L348.infrared
#print axioms L348.bdUpdate
#print axioms L348.bdLayers
#print axioms L348.conserving
#print axioms L348.overlapRoot
