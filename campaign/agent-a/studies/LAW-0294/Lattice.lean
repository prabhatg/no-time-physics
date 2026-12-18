import Mathlib.Data.Real.Sqrt
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Lattice

-- Unit translation eigenvalues on the Brillouin torus.
-- E.g. z = exp(i p) gives ‖z-1‖ = 2 |sin(p/2)|.
theorem torus (z w : ℂ) (hz : ‖z‖=1) :
    ‖z*w-1‖ ≤ ‖z-1‖ + ‖w-1‖ := by
  rw [show z*w-1 = (z-1) + z*(w-1) by ring]
  have h := norm_add_le (z-1) (z*(w-1))
  rwa [norm_mul, hz, one_mul] at h

theorem integerWrap (χ : ℝ → ℂ) (period : ℝ)
    (law : ∀ x y, χ (x+y) = χ x * χ y)
    (unit : ∀ x, ‖χ x‖ = 1)
    (per : ∀ n : ℤ, χ (n*period) = 1)
    (p q : ℝ) (n : ℤ) :
    ‖χ (p+q+n*period)-1‖ ≤ ‖χ p-1‖ + ‖χ q-1‖ := by
  rw [law, per, mul_one, law]
  exact torus _ _ (unit p)

-- Half-angle sine addition. The reciprocal shift may reverse the sign.
theorem sineTriangle (s t c d u : ℝ) (cc : s^2+c^2=1) (dd : t^2+d^2=1)
    (add : |u| = |s*d+c*t|) : 2* |u| ≤ 2* |s|+2* |t| := by
  have hc : |c| ≤ 1 := by nlinarith [sq_abs c,sq_nonneg s]
  have hd : |d| ≤ 1 := by nlinarith [sq_abs d,sq_nonneg t]
  have h := abs_add_le (s*d) (c*t)
  rw [abs_mul,abs_mul] at h
  rw [add]
  nlinarith [mul_le_mul_of_nonneg_left hd (abs_nonneg s),
    mul_le_mul_of_nonneg_right hc (abs_nonneg t)]

noncomputable def size (x y z : ℝ) := Real.sqrt (x^2+y^2+z^2)

theorem normTriangle (a b c x y z r s t : ℝ)
    (hr : |r|≤|a|+|x|) (hs : |s|≤|b|+|y|) (ht : |t|≤|c|+|z|) :
    size r s t ≤ size a b c + size x y z := by
  let p := size a b c
  let q := size x y z
  have hp : 0≤p := Real.sqrt_nonneg _
  have hq : 0≤q := Real.sqrt_nonneg _
  have ep : p^2=a^2+b^2+c^2 := Real.sq_sqrt (by positivity)
  have eq : q^2=x^2+y^2+z^2 := Real.sq_sqrt (by positivity)
  have he : (p*q)^2=(a^2+b^2+c^2)*(x^2+y^2+z^2) := by rw [mul_pow,ep,eq]
  have dot : |a| * |x|+|b| * |y|+|c| * |z| ≤ p*q := by
    by_contra! h
    have h1 := mul_self_lt_mul_self (mul_nonneg hp hq) h
    rw [← sq_abs a,← sq_abs b,← sq_abs c,← sq_abs x,← sq_abs y,← sq_abs z] at he
    nlinarith only [he,h1,sq_nonneg (|a| * |y|-|b| * |x|),
      sq_nonneg (|a| * |z|-|c| * |x|),sq_nonneg (|b| * |z|-|c| * |y|)]
  have aux (i j k : ℝ) (h : |i|≤|j|+|k|) : i^2≤j^2+k^2+2* |j| * |k| := by
    nlinarith only [mul_self_le_mul_self (abs_nonneg i) h,sq_abs i,sq_abs j,sq_abs k]
  change Real.sqrt _ ≤ p+q
  apply (Real.sqrt_le_iff).mpr
  exact ⟨add_nonneg hp hq, by nlinarith only [ep,eq,dot,aux _ _ _ hr,aux _ _ _ hs,aux _ _ _ ht]⟩

def Chord (f : ℝ → ℝ) := ∀ x y, 0≤x → x≤y → x*f y≤y*f x

theorem subadd (f : ℝ → ℝ) (zero : f 0=0) (ch : Chord f)
    (x y : ℝ) (hx : 0≤x) (hy : 0≤y) : f (x+y) ≤ f x+f y := by
  rcases lt_or_eq_of_le (add_nonneg hx hy) with h | h
  · apply le_of_mul_le_mul_left _ h
    linarith [ch x (x+y) hx (by linarith),ch y (x+y) hy (by linarith)]
  · have a : x=0 := by linarith
    have b : y=0 := by linarith
    rw [a,b,zero_add,zero,zero_add]

noncomputable def shell (m p : ℝ) := Real.sqrt (m^2+p^2)

theorem energyTriangle (m n x y k : ℝ) (hk : 0≤k) (h : k≤x+y) :
    shell (m+n) k ≤ shell m x + shell n y := by
  have a := normTriangle m x 0 n y 0 (m+n) k 0 (abs_add_le _ _)
    (by rw [abs_of_nonneg hk]; linarith [le_abs_self x, le_abs_self y])
    (by simp)
  simpa [size,shell] using a

theorem shared (f : ℝ → ℝ) (zero : f 0=0) (ch : Chord f) (mono : StrictMono f)
    (m n x y k : ℝ) (hk : 0≤k) (h : k≤x+y) :
    f (shell (m+n) k) ≤ f (shell m x) + f (shell n y) :=
  (mono.monotone (energyTriangle m n x y k hk h)).trans
    (subadd f zero ch _ _ (Real.sqrt_nonneg _) (Real.sqrt_nonneg _))

theorem strictDecay (f : ℝ → ℝ) (zero : f 0=0) (ch : Chord f) (mono : StrictMono f)
    (m x y k : ℝ) (hk : 0≤k) (h : k≤x+y) (hm : 0<m) (hy : 0<y) :
    f (shell m k) < f (shell m x) + f y := by
  have H : x < shell m x := by
    have h1 : 0≤shell m x := Real.sqrt_nonneg _
    have h2 : (shell m x)^2=m^2+x^2 := Real.sq_sqrt (by positivity)
    nlinarith
  have C : shell m k < shell m x+y := by
    have e : (shell m x)^2=m^2+x^2 := Real.sq_sqrt (by positivity)
    have b : (shell m k)^2=m^2+k^2 := Real.sq_sqrt (by positivity)
    have hx : 0≤shell m x := Real.sqrt_nonneg _
    by_contra! hn
    nlinarith only [b,e,mul_self_le_mul_self hk h,mul_lt_mul_of_pos_right H hy,
      mul_self_le_mul_self (add_nonneg hx hy.le) hn]
  exact lt_of_lt_of_le (mono C) (subadd f zero ch _ _ (Real.sqrt_nonneg _) hy.le)

theorem conversion (f : ℝ → ℝ) (zero : f 0=0) (ch : Chord f) (mono : StrictMono f)
    (m x y k : ℝ) (h : k≤x+y) (hm : 0<m) :
    f k < f (shell m x) + f (shell m y) := by
  have gap (a : ℝ) : a < shell m a := by
    have h1 : 0≤shell m a := Real.sqrt_nonneg _
    have h2 : (shell m a)^2=m^2+a^2 := Real.sq_sqrt (by positivity)
    nlinarith
  have b : k < shell m x + shell m y := by linarith [gap x,gap y]
  exact lt_of_lt_of_le (mono b) (subadd f zero ch _ _ (Real.sqrt_nonneg _) (Real.sqrt_nonneg _))

theorem strictPhoton (f : ℝ → ℝ) (zero : f 0=0) (ch : Chord f) (mono : StrictMono f)
    (x y k : ℝ) (hx : 0<x) (hy : 0<y) (h : k≤x+y)
    (strict : k<x+y ∨ x*f (x+y)<(x+y)*f x) :
    f k < f x+f y := by
  rcases strict with g | g
  · exact lt_of_lt_of_le (mono g) (subadd f zero ch x y hx.le hy.le)
  · apply lt_of_mul_lt_mul_left _ (show 0≤x+y by positivity)
    linarith only [g,ch y (x+y) hy.le (by linarith),
      mul_le_mul_of_nonneg_left (mono.monotone h) (show 0≤x+y by positivity)]

-- z = 3 example with y = |p|². The difference is 12 y² (5 b y − a).
theorem cubicSplit (a b y : ℝ) (hy : 0<y) (h : a<5*b*y) :
    4*(y-a*y^2+b*y^3) < 4*y-a*(4*y)^2+b*(4*y)^3 := by
  nlinarith only [mul_pos (sq_pos_of_pos hy) (sub_pos.mpr h)]

end Lattice
#print axioms Lattice.torus
#print axioms Lattice.integerWrap
#print axioms Lattice.sineTriangle
#print axioms Lattice.normTriangle
#print axioms Lattice.subadd
#print axioms Lattice.energyTriangle
#print axioms Lattice.shared
#print axioms Lattice.strictDecay
#print axioms Lattice.conversion
#print axioms Lattice.strictPhoton
#print axioms Lattice.cubicSplit
