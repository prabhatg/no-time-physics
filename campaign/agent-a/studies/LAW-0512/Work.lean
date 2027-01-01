import Mathlib
namespace L512

def norm2 (x y : ℝ) := x^2+y^2

theorem cofactor (x y a b c d : ℝ) :
    norm2 (x*a-y*b+c) (x*b+y*a+d) -
    norm2 (x*a+y*b+c) (-x*b+y*a-d) = -4*y*(b*c-a*d) := by
  unfold norm2
  ring

theorem delay (x y a b c d p q den : ℝ) :
    4*p*q/den*(norm2 (x*a-y*b+c) (x*b+y*a+d) -
    norm2 (x*a+y*b+c) (-x*b+y*a-d)) =
    -2*(b*c-a*d)*(8*p*q*y/den) := by
  rw [cofactor]
  ring

theorem indirect (w u v : ℝ) :
    norm2 (w*u) (w*v) = w^2*norm2 u v := by unfold norm2; ring

theorem twoPorts (a b c : ℝ) (row : a+b=1) (col : a+c=1) : b=c := by linarith

theorem threePorts (a b c d e : ℝ) (row : a+b+c=1) (col : a+d+e=1) :
    d-b=c-e := by linarith

theorem hiddenCost (d b c e : ℝ) (balance : d-b=c-e)
    (hc : 0 ≤ c) (he : 0 ≤ e) : |d-b| ≤ c+e := by
  rw [abs_le]; constructor <;> linarith

theorem contrastBound (d b : ℝ) (hb : 0 ≤ b) (hd : d ≤ 1) : d-b ≤ 1 := by linarith

theorem characteristic (x : ℝ) :
    (x^2+1)*(((x^2+4)^2)-12*x^2)=16+12*x^2-3*x^4+x^6 := by ring

theorem peak (x : ℝ) (h : x ≠ 0) : 16 < 16+12*x^2-3*x^4+x^6 := by
  have p : 0 < x^2 := by positivity
  have t := mul_pos p (show 0 < (x^2-1.5)^2+9.75 by positivity)
  nlinarith only [t]

theorem cycle (a b c d e f : ℝ) :
    (a*c-b*d)*f+(a*d+b*c)*e = a*(c*f+d*e)+b*(c*e-d*f) := by ring

theorem hiddenImag (x : ℝ) : (x*x-1)*(-1)+(x+x)*x=1+x^2 := by ring

theorem hiddenDet (h : ℝ) :
    (1+h)*((1+h)^2-h^2)-h*(h*(1+h)-h^2)+h*(h^2-h*(1+h)) = 1+3*h := by ring

theorem masked (r : ℝ) : (1+(3*r)^2)/(1+9*r^2)=1 := by
  rw [show 1+(3*r)^2=1+9*r^2 by ring]
  exact div_self (by positivity)

theorem corrected (p s : ℝ) (h : 0 ≤ s) :
    p/(1+s)*(1+s)=p := by
  exact div_mul_cancel₀ _ (by positivity)

theorem scalarLoss (s : ℝ) (h : 0 < s) : 1/(1+s) < 1 := by
  rw [div_lt_iff₀ (by positivity : (0:ℝ)<1+s)]
  linarith

theorem shifted (q t : ℝ) (u : 0 < t) (v : 0 < q) : q^3 < (q+t)^3 := by
  nlinarith only [show 0 < 3*q^2*t+3*q*t^2+t^3 by positivity]

theorem cubic (g k n : ℕ) (h : g ≤ n) (a : 6 ≤ k) : g+6 ≤ n+k := by omega

theorem shortWalk (f b g : ℕ) (h : f+b < g) (w : g ≤ f+b) : False := by omega

theorem cancel (a b c d : ℝ) : (a*c-b*d)^2+(a*d+b*c)^2=(a^2+b^2)*(c^2+d^2) := by ring

theorem erased (x y : ℝ) (h : x=y) : (x+1-y)/2 = 1/2 := by linarith

theorem conditional (p q : ℝ) (h : p ≥ q) : (p+1-q)/2=1/2+|p-q|/2 := by
  rw [abs_of_nonneg (sub_nonneg.mpr h)]
  ring

theorem counted (p q u : ℝ) : u*p-u*q=u*(p-q) := by ring

theorem sky (a b : ℝ) : (1+2*a*Real.cos b)/3=(1+2*a*Real.cos (-b))/3 := by rw [Real.cos_neg]

theorem nested (r p q : ℝ) (hp : 0 < p) (hq : q ≤ 1.0335*p)
    (h : r^2*p=q) : r < 1.017 := by
  by_contra! z
  have d : 1.0335 < r^2 := by nlinarith
  linarith [mul_lt_mul_of_pos_right d hp]

theorem ratio (h : ℝ) (e : 69.52*h=72.30) : h>1.039 := by linarith

theorem shape (x y : ℝ) (a : x ≠ 0) (b : y ≠ 0) : x/y*(y/x)=1 := by field_simp

theorem telescope (x y z : ℝ) (b : y ≠ 0) (c : z ≠ 0) :
    (x/y)*(y/z)=x/z := by field_simp

theorem sink (p q r y t δ : ℝ) (hy : y ≠ 0)
    (hd : δ = -16*p*q*(y+r)*t) :
    δ = -2*(1+r/y)*(8*p*q*y*t) := by
  rw [hd]
  field_simp
  <;> ring

theorem passiveCoherences (a b c d : ℝ) :
    let m := (a+b+2*c)/2
    let n := (a+b-2*d)/2
    m-(a+b)/2 = c ∧ (a+b)/2-n = d := by
  dsimp
  constructor <;> ring

theorem gramProduct (x y z : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z) :
    27*x*y*z ≤ (x+y+z)^3 := by
  have h := mul_nonneg (sq_nonneg (x-y)) (by linarith : 0 ≤ z)
  have k := mul_nonneg (sq_nonneg (x+y-2*z)) (by linarith : 0 ≤ 4*x+4*y+z)
  linarith only [k,h]

theorem visible (x y z r d : ℝ) (hz : 27*x*y*z ≤ r^3) (e : d=2*x*y*z) :
    27*d ≤ 2*r^3 := by linarith

theorem noRef (u v w : ℝ) (h : v=w) (k : u≠0) :
    v/u = w/u := by rw [h]

end L512
#print axioms L512.cofactor
#print axioms L512.delay
#print axioms L512.indirect
#print axioms L512.twoPorts
#print axioms L512.threePorts
#print axioms L512.hiddenCost
#print axioms L512.contrastBound
#print axioms L512.characteristic
#print axioms L512.peak
#print axioms L512.cycle
#print axioms L512.hiddenImag
#print axioms L512.hiddenDet
#print axioms L512.masked
#print axioms L512.corrected
#print axioms L512.scalarLoss
#print axioms L512.shifted
#print axioms L512.cubic
#print axioms L512.shortWalk
#print axioms L512.cancel
#print axioms L512.erased
#print axioms L512.conditional
#print axioms L512.counted
#print axioms L512.sky
#print axioms L512.nested
#print axioms L512.ratio
#print axioms L512.shape
#print axioms L512.telescope
#print axioms L512.sink
#print axioms L512.passiveCoherences
#print axioms L512.gramProduct
#print axioms L512.visible
#print axioms L512.noRef
