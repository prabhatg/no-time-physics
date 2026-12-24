import Mathlib
namespace L465
noncomputable def W (x : ℝ) := 3/2 - 2*x + 3*x^2/2
noncomputable def B (x : ℝ) := 4*x-6*x^2
theorem frequency (x : ℝ) : W x = 5/6 + (3*x-2)^2/6 := by unfold W; ring
theorem restoring (x : ℝ) : 4*W x - B x = 3+3*(2*x-1)^2 := by unfold W B; ring
theorem unstable (x : ℝ) (a : 0<x) (b : x<2/3) : 0 < B x := by
  unfold B
  rw [show 4*x-6*x^2=x*(4-6*x) by ring]
  exact mul_pos a (by linarith)
theorem pressure (x : ℝ) : x*(W x-(1+(1-x)^2/2))/2=x^2*(x-1)/2 := by
  unfold W
  ring
theorem density (x : ℝ) : x*(W x+(1+(1-x)^2/2))/2=x*(3/2-3*x/2+x^2) := by
  unfold W
  ring
theorem dispersion (q z w b : ℝ) (h : (q+z)*(q+z-b)+4*w*z=0) :
    16*w*z=b^2-(2*(q+z)-b)^2 := by linear_combination 4*h
theorem maxGrowth (q z w b : ℝ) (h : (q+z)*(q+z-b)+4*w*z=0) :
    16*w*z ≤ b^2 := by
  rw [dispersion q z w b h]
  exact sub_le_self _ (sq_nonneg _)
theorem saturate (q z w b : ℝ) (p : 2*(q+z)=b) (r : 16*w*z=b^2) :
    (q+z)*(q+z-b)+4*w*z=0 := by
  rw [←p] at r ⊢
  linarith
theorem perPhase (x c : ℝ) (h : c^2-3*c+1=0) :
    B c*W x-B x*W c=(9-6*c)*(x-c)^2 := by
  unfold B W
  linear_combination 6*(c-x)*h
theorem strictPhase (x c : ℝ) (h : c^2-3*c+1=0) (r : c<2/3)
    (a : x≠c) : B x*W c < B c*W x := by
  apply sub_pos.mp
  rw [perPhase x c h]
  exact mul_pos (by linarith) (sq_pos_of_ne_zero (sub_ne_zero.mpr a))
theorem checkpoint : W (1/3)=1 ∧ B (1/3)=2/3 := by unfold W B; norm_num
theorem chargeMassRadius (m v R Q M : ℝ) (q : Q=4*Real.pi*m*v^2*R^3/3)
    (e : M=m*Q) : 3*M=4*Real.pi*m^2*v^2*R^3 := by rw [e,q];ring
theorem physical (v m q e Q M : ℝ) (a : m≠0) (h : Q=v^2*q/m^2) (g : M=v^2*e/m) :
    M*q=Q*m*e := by rw [g,h];field_simp <;> ring
theorem belowFree (e q m : ℝ) (u : 0<q) (h : 0 < m) (a : 2*m^2=3)
    (r : 2*e^2<3*q^2) : e/q < m := by
  apply (div_lt_iff₀ u).mpr
  have g : e^2 < (m*q)^2 := by
    rw [mul_pow]
    have s : 2*m^2*q^2=3*q^2 := by rw [a]
    linarith
  nlinarith [mul_pos h u]
theorem dilation (G V T : ℝ) (h : G+3*(V-T)=0) :
    G+V+T-2*T=2*G/3 := by linarith
theorem falling (e q w G : ℝ) (g : 0<G) (h : e-w*q=2*G/3) :
    w*q-e<0 := by linarith
theorem energyBudget (e q u rad : ℝ) (cost : u*q<e) (r : 0≤rad) :
    e+rad≠u*q := by linarith
theorem fission (e f q r u : ℝ) (a : u*q<e) (b : u*r < f) : u*(q+r)<e+f := by
  linarith
theorem expansion (x : ℝ) : 4*W x+2*x*(-2+3*x)=4*W x-B x := by unfold B;ring
theorem onset : -12*(2/3)*W (2/3)/(4*W (2/3)-B (2/3)) = -2 := by
  unfold W B
  norm_num
theorem integrated (b q : ℝ) : 256*q*(b-q)^3 ≤ 27*b^4 := by
  have h : 27*b^4-256*q*(b-q)^3=(b-4*q)^2*((4*q-5*b)^2+2*b^2) := by ring
  apply sub_nonneg.mp
  rw [h]
  positivity
theorem optimum (b : ℝ) : 256*(b/4)*(b-b/4)^3=27*b^4 := by ring
theorem cellRatio (x y : ℝ) (a : x^2=2*y^2) : (x^3)^2=8*(y^3)^2 := by
  linear_combination (x^4+2*x^2*y^2+4*y^4)*a
theorem sameYield (x y c : ℝ) (h : x=y) : c*x=c*y := by rw [h]
theorem abundance (m f a b : ℝ) (p : 0 < m) (q : 0 < f) (h : a<b) :
    m*f*a < m*f*b := mul_lt_mul_of_pos_left h (mul_pos p q)
end L465
#print axioms L465.frequency
#print axioms L465.restoring
#print axioms L465.unstable
#print axioms L465.pressure
#print axioms L465.density
#print axioms L465.dispersion
#print axioms L465.maxGrowth
#print axioms L465.saturate
#print axioms L465.perPhase
#print axioms L465.strictPhase
#print axioms L465.checkpoint
#print axioms L465.chargeMassRadius
#print axioms L465.physical
#print axioms L465.belowFree
#print axioms L465.dilation
#print axioms L465.falling
#print axioms L465.energyBudget
#print axioms L465.fission
#print axioms L465.expansion
#print axioms L465.onset
#print axioms L465.integrated
#print axioms L465.optimum
#print axioms L465.cellRatio
#print axioms L465.sameYield
#print axioms L465.abundance
