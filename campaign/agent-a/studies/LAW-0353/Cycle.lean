import Mathlib
namespace L353
noncomputable section

-- T = upper shear times lower shear
def cell (r w : ℝ) : Matrix (Fin 2) (Fin 2) ℝ := !![1+r*w, r; w, 1]
theorem unitDet (r w : ℝ) : (cell r w).det=1 := by
  simp [cell,Matrix.det_fin_two]
theorem unitWord {n : ℕ} (v : Fin n → ℝ × ℝ) :
    ((List.ofFn (fun i => cell (v i).1 (v i).2)).prod).det=1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [List.ofFn_succ, List.prod_cons, Matrix.det_mul, unitDet, one_mul]
    exact ih (fun i => v i.succ)
theorem shear (s x y : ℝ) (hs : 1 ≤ s) :
    (x+(s-1/s)*y)^2+y^2 ≤ s^2*(x^2+y^2) := by
  have a : 0 < s := by linarith
  have e : s^2*(x^2+y^2)-((x+(s-1/s)*y)^2+y^2)=(s^2-1)*(x-y/s)^2 := by
    field_simp
    ring
  linarith [mul_nonneg (show 0 ≤ s^2-1 by nlinarith) (sq_nonneg (x-y/s))]
theorem traceOrder (u v : ℝ) (hu : 1 ≤ u) (hv : u ≤ v) :
    u+1/u ≤ v+1/v := by
  have hp : 0 < u := by linarith
  have hq : 0 < v := by linarith
  field_simp
  nlinarith [mul_nonneg (sub_nonneg.mpr hv) (show 0 ≤ u*v-1 by nlinarith)]
theorem integralOrder (x y : ℝ) (hx : 2 < x) (hy : x ≤ y) :
    Real.log ((y+2)/(y-2)) ≤ Real.log ((x+2)/(x-2)) := by
  have a : 0 < x-2 := by linarith
  have b : 0 < y-2 := by linarith
  apply Real.log_le_log (div_pos (by linarith) b)
  rw [div_le_div_iff₀ b a]
  nlinarith
theorem gapBound (m l p F v : ℝ) (hm : 0 < m) (hl : 0 < l) (hp : 0 < p)
    (hf : 0 < F) (h : m*l < p) (e : F ≤ v*l^4) :
    F*m^4 < v*p^4 := by
  have h₀ : 0 < v := pos_of_mul_pos_left (lt_of_lt_of_le hf e) (by positivity)
  have h₁ : (m*l)^4 < p^4 := by gcongr
  calc
    _ ≤ v*l^4*m^4 := mul_le_mul_of_nonneg_right e (by positivity)
    _ = v*(m*l)^4 := by ring
    _ < _ := mul_lt_mul_of_pos_left h₁ h₀
theorem series (m a : ℝ) (ha : 0 < a) (hm : 2*a < m) :
    4/m*(2*a/(m^2-4*a^2)-2*a/(m^2-a^2)) =
    24*a^3/(m*(m^2-4*a^2)*(m^2-a^2)) := by
  have p : 0 < m := by linarith
  have b : 0 < m^2-4*a^2 := by nlinarith
  have c : 0 < m^2-a^2 := by nlinarith
  field_simp
  ring
def cyc (x a b c s : ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  !![x+a+c,-a,-s*c; -a,x+a+b,-b; -s*c,-b,x+b+c]
theorem seam (x a b c : ℝ) :
    (cyc x a b c (-1)).det - (cyc x a b c 1).det = 4*a*b*c := by
  simp [cyc,Matrix.det_fin_three]
  <;> ring
theorem periodic (x a b c : ℝ) :
    (cyc x a b c 1).det = x*(x^2+2*(a+b+c)*x+3*(a*b+b*c+c*a)) := by
  simp [cyc,Matrix.det_fin_three]
  <;> ring
theorem cofactor (a b c : ℝ) :
    (a+b)*(b+c)-b^2 = a*b+b*c+c*a := by ring
theorem channel (a b c : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) :
    (c/a)/(c/b)=b/a := by field_simp
theorem static (r w z : ℝ) (hw : 0 < w) (hz : 0 < z) :
    4*(z*r/4)/(z/w)=w*r := by field_simp
theorem traceGap (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    1/(a+b)<1/a := by
  exact one_div_lt_one_div_of_lt ha (by linarith)
theorem portGain (x y u v : ℝ) (hu : 0 < u) (hv : 0 < v) (hy : 0 < y) :
    ((u*x)/(v*y))/(u/v)=x/y := by field_simp
theorem phaseOrder (x t : ℝ) (ht : 0 < t) (h : 2 < x) (h1 : t ≤ 1) :
    1 < (x+2*t)/(x-2*t) := by
  rw [lt_div_iff₀ (by linarith : 0 < x-2*t)]
  linarith
theorem phaseFlip (x : ℝ) (h : 2 < x) :
    (x+2)/(x-2)*((x-2)/(x+2))=1 := by
  have a : 0 < x-2 := by linarith
  field_simp
theorem linkOrder (a b x y : ℝ) (ha : 0 < a) (hb : 0 < b)
    (hx : 0 < x) (h : x < y) :
    x/(a+b*x)<y/(a+b*y) := by
  have hy : 0 < y := by linarith
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  nlinarith
theorem homogeneity (x y z E : ℝ) (h : x+y+z=2*E) (e : x=y) (f : y=z) :
    x=2*E/3 := by linarith
theorem spectralSplit (b f d : ℝ) (h : b=f) : (b+d)^2-f^2=2*f*d+d^2 := by rw [h];ring
theorem soft (x y z d : ℝ) :
    (x+d)+(y+d)+(z+d)-(x+y+z)=3*d := by ring
theorem curvature (x : ℝ) : 4*(1-6*x)+2=6-24*x := by ring
theorem energy (p m : ℝ) (hm : 0 < m) :
    0 < Real.sqrt (p^2+m^2) := by positivity
theorem thermal (n : ℝ) (hn : 3 ≤ n) : 2/7 < n*(30/7)*(46/1000) := by linarith
theorem contact (p q b f : ℝ) (h : b=f) :
    p*b-q*f=(p-q)*f := by rw [h]; ring
end
end L353
#print axioms L353.unitDet
#print axioms L353.unitWord
#print axioms L353.shear
#print axioms L353.traceOrder
#print axioms L353.integralOrder
#print axioms L353.gapBound
#print axioms L353.series
#print axioms L353.seam
#print axioms L353.periodic
#print axioms L353.cofactor
#print axioms L353.channel
#print axioms L353.static
#print axioms L353.traceGap
#print axioms L353.portGain
#print axioms L353.phaseOrder
#print axioms L353.phaseFlip
#print axioms L353.linkOrder
#print axioms L353.homogeneity
#print axioms L353.spectralSplit
#print axioms L353.soft
#print axioms L353.curvature
#print axioms L353.energy
#print axioms L353.thermal
#print axioms L353.contact
