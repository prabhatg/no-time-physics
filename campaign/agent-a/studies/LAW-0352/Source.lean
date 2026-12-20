import Mathlib
namespace L352
noncomputable section

def heat (sign dim tr : ℝ) := sign*(dim-6*tr)
theorem scalar (x : ℝ) : heat 1 1 x = 1-6*x := by unfold heat; ring
theorem weyl : heat (-1) 2 (2/4) = 1 := by norm_num [heat]
theorem dirac : heat (-1) 4 (4/4) = 2 := by norm_num [heat]
theorem vector : heat 1 4 1 + heat (-2) 1 0 = -4 := by norm_num [heat]
theorem visible (x n : ℝ) :
    (36-8*4)+(9+n)-4*4+4*(1-6*x)=1+n-24*x := by ring
theorem signedVolume (n : ℤ) : 4+2*12-2*(45+n) = -62-2*n := by ring
theorem positivityBand (x : ℝ) : 4-24*x>0 ↔ x<1/6 := by constructor <;> intro h <;> linarith
theorem miss (x a : ℝ) (hx : 0 ≤ x) (ha : 0 ≤ a) (hb : a ≤ 1) :
    (4-24*x)*a ≤ 4 := by nlinarith [mul_nonneg hx ha]
theorem sectorMinimum (s w v : ℕ)
    (bal : s+2*v=68+2*w) (pos : 4*v<s+w) : 57 ≤ s+w+v := by omega
theorem sectorUnique (s w v : ℕ)
    (bal : s+2*v=68+2*w) (pos : 4*v<s+w) (eq : s+w+v=57) :
    s=46 ∧ w=0 ∧ v=11 := by omega
theorem noFermionVector (w v : ℕ) (bal : 2*v=68+2*w) : w < 4*v := by omega
theorem rearrange (x t f : ℝ) (hf : 0 ≤ f) (hg : f ≤ 1) :
    0 ≤ (x-t)*(f-(if x<t then 1 else 0)) := by
  split <;> nlinarith
theorem weighted (b w j q : ℝ) (hb : 0 < b) (hw : 0 < w) (h : j^2 ≤ w*q) :
    b*(49+j)^2 ≤ (2401+b*w)*(b+q) := by
  apply le_of_mul_le_mul_left _ hw
  nlinarith only [sq_nonneg (b*w-49*j),h,
    mul_nonneg (mul_pos hw hb).le (sub_nonneg.mpr h)]
theorem vacuumFloor (b w j q c d : ℝ) (hb : 0 < b) (hw : 0 < w)
    (h : j^2 ≤ w*q) (hc : 0 < c) (hu : c ≤ 49+j) (hd : b+q ≤ d) :
    9*b/(2*(2401+b*w)) ≤ 9*d/(2*c^2) := by
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  have H := weighted b w j q hb hw h
  have hc2 : c^2 ≤ (49+j)^2 := by nlinarith
  nlinarith only [H,mul_le_mul_of_nonneg_left hc2 hb.le,
    mul_le_mul_of_nonneg_left hd (show 0 ≤ 2401+b*w by positivity)]
theorem scaleFree (v c l : ℝ) (hc : c ≠ 0) (hl : l ≠ 0) :
    (-v/(32*Real.pi^2*l^4))*(12*Real.pi*l^2/c)^2 = -9*v/(2*c^2) := by
  have hp := Real.pi_ne_zero
  field_simp
  ring
theorem onShell (k w a b : ℝ) (h : k^2=w^2) :
    k^2*a-3*w^2*a+2*k^2*b = -2*w^2*(a-b) := by rw [h]; ring
theorem traceFactor (w a c : ℝ) :
    -2*w^2*(a-c*a) = -2*(1-c)*w^2*a := by ring
theorem covariant (k w a : ℝ) (h : k^2=w^2) : 3*(w^2-k^2)*a=0 := by rw [h]; ring
theorem elastic (l m a b : ℝ) :
    (l+2*m)*(a+2*b)-4*m*b=(l+2*m)*a+2*l*b := by ring
theorem virial (I P S : ℝ → ℝ) (t : ℝ)
    (first : ∀ x, HasDerivAt I (2*P x) x) (second : HasDerivAt P (S t) t) :
    S t = deriv (deriv I) t / 2 := by
  have h : deriv I = fun x => 2 * P x := funext fun x => (first x).deriv
  rw [h, (second.const_mul 2).deriv]
  ring
theorem tail (a b w V : ℝ) (h : 0 ≤ V) :
    w*(2*V*a*b) ≤ V*(b^2+w^2*a^2) ∧ -(V*(b^2+w^2*a^2)) ≤ w*(2*V*a*b) := by
  constructor
  · nlinarith only [mul_nonneg h (sq_nonneg (b-w*a))]
  · nlinarith only [mul_nonneg h (sq_nonneg (b+w*a))]
theorem komar (p e : ℝ) : (e+3*p)-(e-3*p)=6*p := by ring
theorem gainRoot (r : ℝ) (h : 11*r^2-28*r+11=0) (hr : 1 ≤ r) :
    r=(14+5*Real.sqrt 3)/11 := by
  have a := Real.sq_sqrt (show (0:ℝ) ≤ 3 by norm_num)
  have b : 1 < Real.sqrt 3 := by nlinarith [Real.sqrt_nonneg 3]
  have c : (11*r-14-5*Real.sqrt 3)*(11*r-14+5*Real.sqrt 3)=0 := by nlinarith
  rcases mul_eq_zero.mp c with u|u <;> linarith
theorem gainExclusion (r : ℝ) (h : 1 ≤ r) (h2 : r ≤ 2) :
    7*(2+2*r)^2 ≠ 25*(2+2*r^2) := by
  intro e
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr h2)]
theorem gate (h v k : ℝ) :
    4*(4*h^2+15*h*v+15*v^2+5*k)-3*(5*h+10*v)^2/5 = h^2+20*k := by ring
theorem coordinate (a b : ℝ) : (a=0 ∨ a=1) → a*b*a=a*b := by
  rintro (rfl|rfl) <;> ring

theorem rankFloor (w j q : ℝ) (h : j^2 ≤ w*q) (hw : 0 < w) : j^2/w ≤ q := by
  rw [div_le_iff₀ hw,mul_comm q]
  exact h
theorem stop (w b g : ℝ) (hb : 0 < b) (hw : 0 ≤ w) (hg : 0 < g)
    (h : 9*b/(2*(2401+b*w)) ≤ g) :
    9/(2*g)-2401/b ≤ w := by
  rw [div_le_iff₀ (by positivity)] at h
  rw [sub_le_iff_le_add,div_le_iff₀ (by positivity)]
  apply le_of_mul_le_mul_left _ hb
  have v : b*(w+2401/b)=b*w+2401 := by field_simp; ring
  rw [← mul_assoc, v]
  linarith
theorem isotropic (l m r z : ℝ) (h : (l+2*m)*r=4*m*z) :
    (l+2*m)*r-4*m*z=0 := by rw [h];ring
theorem twoMass (u v a b : ℝ) (h : u+v=0) (h2 : a*u+b*v=0) (t : a ≠ b) :
    u=0 ∧ v=0 := by
  have eq : (a-b)*u=0 := by linear_combination h2-b*h
  have hu := (mul_eq_zero.mp eq).resolve_left (sub_ne_zero.mpr t)
  exact ⟨hu,by linarith⟩
theorem factor (s f a c : ℝ) (h : s=2*f) :
    (s-2*f)*a=0 ∧ (s+f-4*c)*a=(3*f-4*c)*a := by rw [h]; constructor <;> ring
end
end L352
#print axioms L352.scalar
#print axioms L352.weyl
#print axioms L352.dirac
#print axioms L352.vector
#print axioms L352.visible
#print axioms L352.signedVolume
#print axioms L352.positivityBand
#print axioms L352.miss
#print axioms L352.sectorMinimum
#print axioms L352.sectorUnique
#print axioms L352.noFermionVector
#print axioms L352.rearrange
#print axioms L352.weighted
#print axioms L352.vacuumFloor
#print axioms L352.scaleFree
#print axioms L352.onShell
#print axioms L352.traceFactor
#print axioms L352.covariant
#print axioms L352.elastic
#print axioms L352.virial
#print axioms L352.tail
#print axioms L352.komar
#print axioms L352.gainRoot
#print axioms L352.gainExclusion
#print axioms L352.gate
#print axioms L352.coordinate
#print axioms L352.rankFloor
#print axioms L352.stop
#print axioms L352.isotropic
#print axioms L352.twoMass
#print axioms L352.factor
