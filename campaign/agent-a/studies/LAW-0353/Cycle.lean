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
  rw [div_le_div_iff₀ hp hq]
  nlinarith [mul_nonneg (sub_nonneg.mpr hv) (show 0 ≤ u*v-1 by nlinarith)]
theorem integralOrder (x y : ℝ) (hx : 2 < x) (hy : x ≤ y) :
    Real.log ((y+2)/(y-2)) ≤ Real.log ((x+2)/(x-2)) := by
  have a : 0 < x-2 := by linarith
  have b : 0 < y-2 := by linarith
  apply Real.log_le_log (div_pos (by linarith) b)
  rw [div_le_div_iff₀ b a]
  nlinarith
theorem gapBound (m l p F v : ℝ) (hm : 0 < m) (hl : 0 < l)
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
  ring
theorem periodic (x a b c : ℝ) :
    (cyc x a b c 1).det = x*(x^2+2*(a+b+c)*x+3*(a*b+b*c+c*a)) := by
  simp [cyc,Matrix.det_fin_three]
  ring
theorem cofactor (a b c : ℝ) :
    (a+b)*(b+c)-b^2 = a*b+b*c+c*a := by ring
theorem channel (a b c : ℝ) (ha : 0 < a) (_hb : 0 < b) (hc : 0 < c) :
    (c/a)/(c/b)=b/a := by field_simp; ring
theorem static (r w z : ℝ) (_hw : 0 < w) (hz : 0 < z) :
    4*(z*r/4)/(z/w)=w*r := by field_simp; ring
theorem traceGap (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    1/(a+b)<1/a := by
  exact one_div_lt_one_div_of_lt ha (by linarith)
theorem portGain (x y u v : ℝ) (hu : 0 < u) (hv : 0 < v) (hy : 0 < y) :
    ((u*x)/(v*y))/(u/v)=x/y := by field_simp; ring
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
def tf (t tr g : ℝ) := t-tr*g/4
theorem dropOut (t tr g v : ℝ) : tf (t-v*g) (tr-4*v) g=tf t tr g := by
  unfold tf
  ring
theorem fixedVariation (K R V dVol : ℝ) (h : dVol=0) :
    K*R + V*dVol = K*R := by simp [h]
theorem response (G C A L : ℝ) (h : C*A*G=12*Real.pi*L^2)
    (hc : 0<C) (ha : 0<A) : G=12*Real.pi*L^2/(C*A) := by
  rw [eq_div_iff (by positivity : C*A ≠ 0),mul_comm G]
  exact h
theorem bianchi (dR dT k : ℝ) (h : dR/2-dR/4=k*(0-dT/4)) :
    dR+k*dT=0 := by linarith
theorem floorScope (rho G V C b : ℝ) (hc : 0<C)
    (ident : 2*C^2*(rho*G^2)=9*|V|) (prior : 2*C^2*b ≤ 9*|V|) :
    b ≤ rho*G^2 := by
  apply le_of_mul_le_mul_left _ (show 0 < 2*C^2 by positivity)
  rw [ident]
  exact prior
theorem bypass (G b : ℝ) (hb : 0<b) :
    ∃ rho : ℝ, rho*G^2 < b ∧ ∀ t tr g v : ℝ, tf (t-v*g) (tr-4*v) g=tf t tr g := by
  exact ⟨0, by simpa using hb, dropOut⟩
theorem chiral (x : ℝ) : (2:ℝ)-2=0 ∧ 2*(1-6*x)+1=3-12*x := by constructor <;> ring
theorem vector : (2:ℝ)-2=0 ∧ (-4:ℝ)+1= -3 := by norm_num
theorem mssm (x : ℝ) : 49*(3-12*x)-12*3=111-588*x ∧
    52*(3-12*x)-12*3=120-624*x := by constructor <;> ring
theorem countCov (a b v : ℝ) (ha : 0<a) (hb : 0<b) :
    a*v/(a*b)=v/b := by field_simp; ring
theorem bridge (x y z : ℝ) (h : x ≤ y) : x-z ≤ y-z := by linarith
theorem noNoise (a b : ℝ) (h : a-b=0) : a=b := by linarith
theorem clockRatio (m k : ℝ) (hk : 0<k) :
    (k*m)/k=m := by field_simp

-- Under a common additive shift in action per mark, the variance
-- of the compound Poisson sum cannot be invariant for both signs.
theorem poissonShift (m q d : ℝ) (hd : d ≠ 0)
    (hp : q+2*d*m+d^2=q) (hn : q-2*d*m+d^2=q) : False := by
  nlinarith [sq_pos_of_ne_zero hd]
theorem innovation (x y r : ℝ) (h : y = r*x) :
    y^2+x^2-2*x^2=(r^2-1)*x^2 := by rw [h]; ring
theorem tension (mu sig a : ℝ) (h : 0 < a)
    (h₁ : mu ≤ 2*sig) (h₂ : sig*a ≤ 1/10)
    (h₃ : 1/5 < mu*a) : False := by
  linarith [mul_le_mul_of_nonneg_right h₁ h.le]
theorem pressure (rho p dr : ℝ) (h : dr=3*(rho+p)) (e : p= -rho) :
    dr=0 := by linarith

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
#print axioms L353.dropOut
#print axioms L353.fixedVariation
#print axioms L353.response
#print axioms L353.bianchi
#print axioms L353.floorScope
#print axioms L353.bypass
#print axioms L353.chiral
#print axioms L353.vector
#print axioms L353.mssm
#print axioms L353.countCov
#print axioms L353.bridge
#print axioms L353.noNoise
#print axioms L353.clockRatio
#print axioms L353.poissonShift
#print axioms L353.innovation
#print axioms L353.tension
#print axioms L353.pressure
