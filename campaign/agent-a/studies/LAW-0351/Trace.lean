import Mathlib
namespace L351
noncomputable section

-- Planck units, dots in Einstein proper time
theorem tracker (b h u dh du r p V dV : ℝ)
    (fr : 3*h^2 = r+V+u^2/2) (ray : 2*dh = -(r+p+u^2))
    (kg : du+3*h*u+dV = -b*(r-3*p)) :
    du+2*b*dh+3*h*(u+2*b*h) = 2*b*(p+V)-dV := by
  linear_combination 2*b*fr + b*ray + kg

theorem decay (a y h : ℝ → ℝ) (t : ℝ)
    (ha : HasDerivAt a (a t*h t) t)
    (hy : HasDerivAt y (-3*h t*y t) t) :
    HasDerivAt (fun s => (a s)^3*y s) 0 t := by
  convert (ha.pow 3).mul hy using 1
  ring

theorem vacuumDefect (b v l A : ℝ) :
    2*b*(v*A^2+l*A^4)-(2*b*v*A^2+4*b*l*A^4) = -2*b*l*A^4 := by ring

theorem uncompensated (b l A : ℝ) (hb : b ≠ 0) (hl : l ≠ 0) (ha : A ≠ 0) :
    -2*b*l*A^4 ≠ 0 := by exact mul_ne_zero (mul_ne_zero (mul_ne_zero (by norm_num) hb) hl) (pow_ne_zero _ ha)

theorem onBranch (b H r V : ℝ) (hf : 3*H^2 = r+V+(-2*b*H)^2/2) :
    (3-2*b^2)*H^2=r+V := by linarith

theorem dustLaw (e A H J r V : ℝ) (he : e < 1) (ha : 0 < A)
    (hf : (3-e)*H^2=A^4*r+V*A^2) (hj : A*J=(1-e)*H) :
    J^2=(1-e)^2*(A^2*r+V)/(3-e) := by
  have h : 0 < 3-e := by linarith
  rw [eq_div_iff (ne_of_gt h)]
  apply mul_left_cancel₀ (pow_ne_zero 2 (ne_of_gt ha))
  calc
    _ = (3-e)*(A*J)^2 := by ring
    _ = (1-e)^2*((3-e)*H^2) := by rw [hj]; ring
    _ = _ := by rw [hf]; ring

theorem slip (e : ℝ) (h : 0 ≤ e) (u : e < 1) :
    (1-(1-e)/(1+e))/((1-e)/(1+e)) = 2*e/(1-e) := by
  have h1 : 0 < 1-e := by linarith
  field_simp
  ring

theorem bound (e d : ℝ) (he : 0 ≤ e) (hd : d < 2) :
    2*e/(1+e) ≤ d ↔ e ≤ d/(2-d) := by
  rw [div_le_iff₀ (by positivity), le_div_iff₀ (by linarith)]
  constructor <;> intro h <;> nlinarith

theorem growthMode (n v : ℝ) :
    n^2*v*(1-v)/2 + (-n*v/2)^2 + (2-n*v/2)*(-n*v/2) - n*(n-2)*v/2 = 0 := by ring

theorem matterGrowth (n : ℝ) :
    (n-2)^2 + (2-n/2)*(n-2) - n*(n-2)/2=0 := by ring

theorem growthSlip (n : ℝ) (hn : 2 < n) :
    (n*(n-2))*((1+1/(n-2))/2)=n*(n-1)/2 := by
  have h : 0 < n-2 := by linarith
  field_simp
  ring

theorem lensProduct (n B t : ℝ) :
    n*(n-1)*B*t/6 = (n-1)/2*(n*B*t/3) := by ring

theorem traceRatio (e : ℝ) (he : 0 ≤ e) :
    (1-3*e)/(1+e) = 2*((1-e)/(1+e))-1 := by
  field_simp
  ring

theorem nullCost (b k u r : ℝ) (h : k^2 ≤ r) : (b*k)^2 ≤ b^2*r+u^2 := by
  nlinarith [mul_nonneg (sq_nonneg b) (sub_nonneg.mpr h), sq_nonneg u]

theorem nullLimit (d s e : ℝ) (he : 0 < e) (h : 2*d^2 ≤ e*(2*s+2*d^2)) :
    (1/e-1)*d^2 ≤ s := by
  rw [sub_mul, one_mul, one_div, inv_mul_eq_div, sub_le_iff_le_add, div_le_iff₀ he]
  linarith

theorem flatRigidity (e d : ℝ) (h : 2*d^2 ≤ e*0) : d=0 := by nlinarith

-- In a Jordan null-vacuum segment the inverse power of the
-- conformal factor is concave, with p=1/epsilon_max - 1.
theorem focus (D : Set ℝ) (hd : Convex ℝ D) (w u v : ℝ → ℝ) (p : ℝ)
    (hp : 0 < p) (hw : ∀ x, HasDerivAt w (u x) x)
    (hu : ∀ x, HasDerivAt u (v x) x)
    (hc : ∀ x ∈ interior D, p*(u x)^2 ≤ v x) :
    ConcaveOn ℝ D (fun x => Real.exp (-p*w x)) := by
  let F := fun x => Real.exp (-p*w x)
  let G := fun x => F x * (-p*u x)
  have der : ∀ x, HasDerivAt F (G x) x := fun x => ((hw x).const_mul (-p)).exp
  have der2 : ∀ x, HasDerivAt G (G x * (-p*u x) + F x * (-p*v x)) x :=
    fun x => (der x).mul ((hu x).const_mul (-p))
  apply concaveOn_of_hasDerivWithinAt2_nonpos hd
    (fun x _ => (der x).continuousAt.continuousWithinAt)
    (fun x _ => (der x).hasDerivWithinAt) (fun x _ => (der2 x).hasDerivWithinAt)
  intro x hx
  have hf : 0 < F x := Real.exp_pos _
  change G x * (-p*u x) + F x * (-p*v x) ≤ 0
  unfold G
  linarith [mul_nonneg (mul_pos hf hp).le (sub_nonneg.mpr (hc x hx))]

theorem recoil (m n : ℝ) (hm : 0 < m) (hn : m < n) :
    let a := (n^2-m^2)/(2*m)
    let d := (n^2-m^2)/(2*n)
    2*a*d = (n-m)*(a+d) ∧ m*a=n*d := by
  have hp : 0 < n := by linarith
  dsimp
  constructor <;> field_simp <;> ring

theorem ion (m n g : ℝ) (hm : 0 < m) (hn : 0 < n) (hg : 0 < g) :
    let mu := m*n/(m+n)
    let D := 3*mu*g^2/8
    let M := m+n-mu*g^2/2
    D*(M+4*D/3)*(1/(m*g))*(1/(n*g))=3/8 := by
  dsimp
  field_simp
  ring

theorem form (a b z : ℝ) :
    a^2-z*b^2-(a-z*b)^2 = 2*z*(a-z*b)*b+z*(z-1)*b^2 := by ring

theorem radiusUnique (z a v w : ℝ) (hz : 1 ≤ z) (ha : 0 < a)
    (hv : 0 ≤ v) (hw : 0 ≤ w)
    (h : 2*z*a*v+z*(z-1)*v^2=2*z*a*w+z*(z-1)*w^2) : v=w := by
  have p : 0 < z := by linarith
  have q : 0 ≤ z-1 := by linarith
  have f : 0 < 2*z*a+z*(z-1)*(v+w) := by positivity
  apply mul_right_cancel₀ (ne_of_gt f)
  linarith

theorem charges (m d x y z : ℝ) (h : (m+d)*y-m*x=d*z) :
    (m+d)*(y-x)=d*(z-x) := by linarith

theorem load (m b d : ℝ) : m+d+(b-d)=m+b := by ring
theorem traceWave (w k a : ℝ) (h : k^2=w^2) :
    -k^2*a+3*w^2*a=2*w^2*a := by rw [h]; ring
theorem conserved (b w k : ℝ) :
    (-w)*(-k^2*b)+k*(-w*k*b)=0 ∧ (-w)*(-w*k*b)+k*(-w^2*b)=0 := by constructor <;> ring
theorem improvement (w k a : ℝ) (h : k^2=w^2) : (k^2-w^2)*a=0 := by rw [h]; ring
theorem noChange (m s g : ℝ) (h : g>0) (hs : s>0) :
    (s*m)/(s*g)=m/g := by
  field_simp
  ring
theorem kinematicAlias (a b t : ℝ) : (t*a)*(t*b)=t^2*(a*b) := by ring

theorem flatFraction (d : ℝ) (hd : 1 < d)
    (_g : 0 < Real.Gamma (3*d/2)) :
    2 * (1/2 : ℝ) * ((d-1)*Real.Gamma (d/2+1)*Real.Gamma (d-1)/Real.Gamma (3*d/2))
      = Real.Gamma (d+1)*Real.Gamma (d/2)/(2*Real.Gamma (3*d/2)) := by
  have h : d - 1 ≠ 0 := by linarith
  have a := Real.Gamma_add_one h
  rw [sub_add_cancel] at a
  rw [Real.Gamma_add_one (by linarith : d/2 ≠ 0), Real.Gamma_add_one (by linarith : d ≠ 0), a]
  field_simp
  ring

theorem slopeSeries (m : ℝ) :
    (m+1)*(m+2)*(2*(m+1)+1)/6 - m*(m+1)*(2*m+1)/6 = (m+1)^2 ∧
    (m+1)*(2*(m+1)+1)-m*(2*m+1) = 4*m+3 := by constructor <;> ring

theorem fifth (H v : ℝ) :
    5*(30*H+36*v)=54*(5*H+10*v)-120*(H+3*v) := by ring

theorem projector {ι : Type} [Fintype ι] [DecidableEq ι] (p : ι → ℝ)
    (hp : ∀ i, p i = 0 ∨ p i = 1) :
    Matrix.diagonal p * Matrix.diagonal p = Matrix.diagonal p := by
  rw [Matrix.diagonal_mul_diagonal]
  have eq : (fun i => p i * p i) = p := by
    funext i
    rcases hp i with h|h <;> simp [h]
  rw [eq]

theorem compression {ι : Type} [Fintype ι] [DecidableEq ι] (P W : Matrix ι ι ℂ)
    (hp : P * P = P) : P * (P * W * P) * P = P * W * P := by
  simp only [← mul_assoc, hp]
  rw [mul_assoc (P * W), hp]

theorem countTie (a g r : ℝ) (ha : 0 < a) :
    (r/a^4)*(a^2*g)^2 = r*g^2 := by
  field_simp
  ring

theorem affineAlias (n h v d : ℝ) :
    n*h/6 + v+(n-2)*d = n*(h+6*d)/6 + (v-2*d) := by ring

theorem recover (h v k : ℝ) :
    4*(4*h^2+15*h*v+15*v^2+5*k)-3*(5*h+10*v)^2/5 = h^2+20*k := by ring

theorem stressRival (w k a c : ℝ) (h : k^2=w^2) :
    k^2*a-3*w^2*a+2*c*k^2*a = -2*(1-c)*w^2*a := by rw [h]; ring

theorem capacity (K k pure mixed : ℕ) (h : k=pure+mixed)
    (r : pure+2*mixed ≤ K) : mixed ≤ min k (K-k) ∧ 2*k-K ≤ pure := by omega

end
end L351
#print axioms L351.tracker
#print axioms L351.decay
#print axioms L351.vacuumDefect
#print axioms L351.uncompensated
#print axioms L351.onBranch
#print axioms L351.dustLaw
#print axioms L351.slip
#print axioms L351.bound
#print axioms L351.growthMode
#print axioms L351.matterGrowth
#print axioms L351.growthSlip
#print axioms L351.lensProduct
#print axioms L351.traceRatio
#print axioms L351.nullCost
#print axioms L351.nullLimit
#print axioms L351.flatRigidity
#print axioms L351.focus
#print axioms L351.recoil
#print axioms L351.ion
#print axioms L351.form
#print axioms L351.radiusUnique
#print axioms L351.charges
#print axioms L351.load
#print axioms L351.traceWave
#print axioms L351.conserved
#print axioms L351.improvement
#print axioms L351.noChange
#print axioms L351.kinematicAlias
#print axioms L351.flatFraction
#print axioms L351.slopeSeries
#print axioms L351.fifth
#print axioms L351.projector
#print axioms L351.compression
#print axioms L351.countTie

#print axioms L351.affineAlias
#print axioms L351.recover
#print axioms L351.stressRival
#print axioms L351.capacity
