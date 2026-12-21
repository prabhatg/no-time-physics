import Mathlib

noncomputable section
namespace L383
open Finset

theorem overlap (b u v p q d : ℝ) (hu : b - p ≤ u) (hv : b - q ≤ v)
    (hd : 0 < d) (h : p + q ≤ (2 - d)*b) : b ≤ (u+v)/d := by
  apply (le_div_iff₀ hd).mpr
  nlinarith

theorem excess (t r u k : ℝ) (hp : 0 < k*(t+r))
    (h : k*(t^2-r^2)=u) : t-r = u/(k*(t+r)) := by
  apply (eq_div_iff hp.ne').mpr
  rw [← h]
  ring

theorem void (a b i : ℝ) (ha : i ≤ a) (hb : i ≤ b) :
    (a+b)/2 ≤ a+b-i := by linarith

theorem shared (s c : ℝ) (hs : s ≠ 0) (j h l : ℕ) (hn : h+l=2*j) :
    s^h * (c/s)^(2*j) = c^h * (c/s)^l := by
  rw [← hn, pow_add, ← mul_assoc, ← mul_pow, mul_div_cancel₀ _ hs]

theorem pin (u v : ℝ) : 2*u*v ≤ u^2+v^2 := by nlinarith [sq_nonneg (u-v)]

theorem thinning (e r : ℝ) (he : e ≠ 0) (hr : r ≠ 0) (j : ℕ) (w : ℝ) :
    e^(j+1)/e*(w/(e*r))^j = (w/r)^j := by
  rw [pow_succ, mul_div_cancel_right₀ _ he, ← mul_pow]
  congr 1
  field_simp <;> ring

theorem jensen (p u v : ℝ) (hp : 0 ≤ p) (hq : p ≤ 1) :
    (p*u+(1-p)*v)^2 ≤ p*u^2+(1-p)*v^2 := by
  nlinarith [mul_nonneg (mul_nonneg hp (sub_nonneg.mpr hq)) (sq_nonneg (u-v))]

theorem spectralTail (a b c d : ℝ) (hab : a ≤ b + c) (hbc : b ≤ d) :
    a ≤ d + c := by linarith

theorem resolvent (x y z : ℂ) (hx : x ≠ z) (hy : y ≠ z) :
    1/(x-z) - 1/(y-z) = (y-x)/((x-z)*(y-z)) := by
  have p := sub_ne_zero.mpr hx
  have q := sub_ne_zero.mpr hy
  field_simp
  <;> ring

theorem traceBound (a b c d : ℝ) (ha : 0 ≤ a) (hb : 0 < b)
    (h : b^2 ≤ a*c) (k : c^2 ≤ b*d) : b^3 ≤ a^2*d := by
  have t : (b^2)^2 ≤ (a*c)^2 := pow_le_pow_left₀ (sq_nonneg b) h 2
  apply le_of_mul_le_mul_right _ hb
  calc
    _ = (b^2)^2 := by ring
    _ ≤ (a*c)^2 := t
    _ = a^2*c^2 := by ring
    _ ≤ a^2*(b*d) := mul_le_mul_of_nonneg_left k (sq_nonneg a)
    _ = _ := by ring

theorem traceFourth (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    (x+y)^4 ≤ 8*(x^4+y^4) := by
  nlinarith [sq_nonneg (x^2-y^2), sq_nonneg ((x-y)*(x+y)),
    mul_nonneg (mul_nonneg hx hy) (sq_nonneg (x-y))]

theorem positivePair (x : ℝ) : max x 0 - max (-x) 0 = x := by
  rcases le_total 0 x with h|h
  · rw [max_eq_left h, max_eq_right (neg_nonpos.mpr h), sub_zero]
  · rw [max_eq_right h, max_eq_left (neg_nonneg.mpr h)]
    ring

theorem radial (p n : ℝ) (hp : p ≠ 0) (hn : n ≠ 0) :
    p * (1/(8*p^2*n^2)) * (1/(8*p*n)) = 1/(64*p^2*n^3) := by
  field_simp
  <;> ring

theorem mode (a b u v : ℂ) :
    v*(a-1)-u*(b-1)-((1-v)*(1-a)-(1-u)*(1-b)) = a-b := by ring

theorem massPole (a b m : ℝ) (ha : 0 < a) (hab : a < b) (hm : 0 ≤ m) :
    a/(a+m) ≤ b/(b+m) := by
  apply (div_le_div_iff₀ (by linarith) (by linarith)).mpr
  nlinarith

theorem coneDrop (a b y z : ℝ) (hz : 0 < z) (hy : 0 ≤ y)
    (h1 : a^2=z^2-y/4) (h2 : b^2=z^2-y) (h3 : a+b ≤ 2*z)
    (h4 : b ≤ a) : 3*y/(8*z) ≤ a-b := by
  apply (div_le_iff₀ (by linarith : 0 < 8*z)).mpr
  nlinarith [mul_le_mul_of_nonneg_left h3 (sub_nonneg.mpr h4)]

theorem slope (r h d k : ℝ) :
    ((4*(r+3)*h+k+4*d)-(4*r*h+k+4*d))/12=h := by ring

theorem moments (r d w t u v k : ℝ) :
    ((r+3*w+d)^2 + 4*r*w + u-9*w^2+k*d^2 + 10*t*(r+3*w+d)+5*v)
      - (r+3*w+d+3*t)^2 =
    4*r*(w+t)+6*(w+t)^2+4*t*d+k*d^2+(u-15*w^2)+5*(v-3*t^2) := by ring

theorem detector (r w t d : ℝ) : (r+3*w+d+3*t)-r-3*(w+t)=d := by ring

theorem radar (r b : ℝ) : (2*r+b-b)/2=r := by ring

theorem metricRival (r a b : ℝ) : 2*(r+a)+(b-2*a) = 2*r+b := by ring

theorem scale (r t a : ℝ) (ha : a ≠ 0) :
    (r/a^4)*(a*t)^4 = r*t^4 := by field_simp <;> ring

theorem gauge (p q r a b : ℂ) (hq : q ≠ 0) :
    (p*a/q)*(q*b/r) = p*(a*b)/r := by
  rw [← mul_div_assoc]
  congr 1
  field_simp <;> ring

theorem interference (d k : ℝ) : (d+k)-(d-k)=2*k := by ring

def mask {α : Type} (p : ℝ) (F : List α → ℝ) : List α → ℝ
  | [] => F []
  | x::xs => (1-p)*mask p F xs + p*mask p (fun ys => F (x::ys)) xs

theorem mask_linear {α : Type} (p a b : ℝ) (F G : List α → ℝ) (xs : List α) :
    mask p (fun ys => a*F ys+b*G ys) xs = a*mask p F xs + b*mask p G xs := by
  induction xs generalizing F G with
  | nil => simp [mask]
  | cons x xs ih =>
    simp only [mask]
    rw [ih F G, ih (fun ys => F (x::ys)) (fun ys => G (x::ys))]
    ring

theorem tower {α : Type} (p q : ℝ) (xs : List α) (F : List α → ℝ) :
    mask p (mask q F) xs = mask (p*q) F xs := by
  induction xs generalizing F with
  | nil => simp [mask]
  | cons x xs ih =>
    simp only [mask]
    rw [mask_linear p (1-q) q (mask q F) (mask q (fun ys => F (x::ys))), ih, ih]
    ring

theorem countTower {α : Type} (p q : ℝ) (xs : List α) (w : ℕ → ℝ) :
    mask p (mask q (fun ys => w ys.length)) xs =
      mask (p*q) (fun ys => w ys.length) xs := tower p q xs _

theorem conditionalMean {α : Type} (e p : ℝ) (hp : p ≠ 0) (F : List α → ℝ)
    (xs : List α) : mask p (mask (e/p) F) xs = mask e F xs := by
  rw [tower, mul_div_cancel₀ _ hp]

theorem passive (x y v : ℝ) :
    v*(1-x) + x*(v*(1-y)) = v*(1-x*y) := by ring

theorem twoBath (x y v w : ℝ) :
    v*(1-x)+x*(w*(1-y))-v*(1-x*y) = x*(1-y)*(w-v) := by ring

theorem contact (p q w : ℝ) : (w/q)/p = w/(p*q) := by
  simp only [div_eq_mul_inv, mul_inv_rev]; ring

theorem variance (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    (a+b)^2 > a^2 := by nlinarith

theorem nonunique (e w : ℝ) (he : e ≠ 0) :
    1+e*((w-1)/e)=w := by rw [mul_div_cancel₀ _ he]; ring
end L383
#print axioms L383.overlap
#print axioms L383.excess
#print axioms L383.void
#print axioms L383.shared
#print axioms L383.pin
#print axioms L383.thinning
#print axioms L383.jensen
#print axioms L383.spectralTail
#print axioms L383.resolvent
#print axioms L383.traceBound
#print axioms L383.traceFourth
#print axioms L383.positivePair
#print axioms L383.radial
#print axioms L383.mode
#print axioms L383.massPole
#print axioms L383.coneDrop
#print axioms L383.slope
#print axioms L383.moments
#print axioms L383.detector
#print axioms L383.radar
#print axioms L383.metricRival
#print axioms L383.scale
#print axioms L383.gauge
#print axioms L383.interference
#print axioms L383.mask_linear
#print axioms L383.tower
#print axioms L383.countTower
#print axioms L383.conditionalMean
#print axioms L383.passive
#print axioms L383.twoBath
#print axioms L383.contact
#print axioms L383.variance
#print axioms L383.nonunique
