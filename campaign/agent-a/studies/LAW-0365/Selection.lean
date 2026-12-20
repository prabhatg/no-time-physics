import Mathlib
noncomputable section
namespace W365

variable {ι : Type} [Fintype ι]
theorem residual (w p s : ι → ℝ) (b : ℝ) (hw : ∀ i, 0 ≤ w i) :
 2*b*(∑ i, w i*p i*s i) - b^2*(∑ i, w i*(s i)^2) ≤ ∑ i, w i*(p i)^2 := by
 rw [Finset.mul_sum,Finset.mul_sum,← Finset.sum_sub_distrib]
 apply Finset.sum_le_sum
 intro i _
 nlinarith [mul_nonneg (hw i) (sq_nonneg (p i-b*s i))]

theorem response (v c l : ℝ) (hl : 0<l)
 (h : ∀ b : ℝ, 2*b*c-b^2*l ≤ v) : c^2 ≤ l*v := by
 have g := h (c/l)
 rw [show 2*(c/l)*c-(c/l)^2*l = c^2/l by field_simp;ring] at g
 rw [div_le_iff₀ hl] at g
 linarith

theorem noise (v c l a r : ℝ) (hl : 0<l) (ha : 0<a)
 (h : c^2≤l*v) (e : c=a*(r-1)) : (1-r)^2/l ≤ v/a^2 := by
 rw [div_le_div_iff₀ hl (by positivity)]
 rw [e] at h
 convert h using 1 <;> ring

theorem clamp (p q z : ℝ) (hp : 0 ≤ p) (hp' : p ≤ 1)
 (h : q=max 0 (min 1 z)) : 0 ≤ (p-q)*(q-z) := by
 subst q
 by_cases h0 : z ≤ 0
 · rw [min_eq_right (by linarith : z ≤ 1),max_eq_left h0]
   exact mul_nonneg (by linarith) (by linarith)
 by_cases h1 : 1 ≤ z
 · rw [min_eq_left h1,max_eq_right (by norm_num : (0:ℝ)≤1)]
   exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
 rw [min_eq_right (by linarith : z ≤ 1),max_eq_right (by linarith : 0 ≤ z)]
 simp
theorem sharp (w p q z : ι → ℝ) (hw : ∀ i, 0 ≤ w i)
 (hc : ∀ i, 0 ≤ (p i-q i)*(q i-z i))
 (hz : ∑ i, w i*(p i-q i)*z i=0) :
 (∑ i, w i*(p i-q i)^2) + (∑ i,w i*q i^2) ≤ ∑ i,w i*p i^2 := by
 have t : (∑ i, w i*(p i-q i)^2) + (∑ i,w i*q i^2) +
     2*(∑ i, w i*(p i-q i)*z i) ≤ ∑ i,w i*p i^2 := by
   rw [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
   apply Finset.sum_le_sum
   intro i _
   nlinarith [mul_nonneg (hw i) (hc i)]
 simpa [hz] using t

theorem varianceCap (x : ℝ) (h : 0≤x) (h' : x≤1) : x^2≤x := by nlinarith
theorem flatBudget (v a l : ℝ) (h : 0<a) (hl : 0<l)
 (h1 : a^2≤l*v) (h2 : v≤a-a^2) : a*(l+1)≤l := by
 apply le_of_mul_le_mul_left _ h
 nlinarith [mul_le_mul_of_nonneg_left h2 hl.le]

theorem twoLag (x y : ℝ) (h : x+y= -1) (j : x+2*y=0) :
 x^2+y^2=5 := by
 rw [show x = -2 by linarith, show y = 1 by linarith]
 norm_num
theorem twoBound (l v b c : ℝ) (hl : 0<l)
 (g : ∀ x y : ℝ, 2*(x*b+y*c)-l*(x^2+y^2) ≤ v) : b^2+c^2≤l*v := by
 have k := g (b/l) (c/l)
 rw [show 2*(b/l*b+c/l*c)-l*((b/l)^2+(c/l)^2)=(b^2+c^2)/l by field_simp;ring] at k
 rw [div_le_iff₀ hl] at k
 linarith

theorem second (l a v : ℝ) (hl : 0<l)
 (h : a^2/l + 2*a^2/l^2 ≤ v) : a^2*(l+2) ≤ v*l^2 := by
 rw [show a^2/l+2*a^2/l^2=a^2*(l+2)/l^2 by field_simp;ring] at h
 exact (div_le_iff₀ (by positivity : 0 < l^2)).mp h

theorem step (w p q l k : ℝ) (h : l*w=p*(k+1)) :
 l*w*q=p*((k+1)*q) := by rw [h];ring
theorem truncated (k m : ℕ) :
 min (k+1) m - min k m = if k < m then 1 else 0 := by split <;> omega
theorem selection (u v d : ℝ) :
 (u+d)*(v-d)-(u*v)=(v-u)*d-d^2 := by ring
theorem support (x y : ℝ) (hx : 0<x) (hy : 0<y)
 (h : x≤y) : 1/y ≤ 1/x := by rw [div_le_div_iff₀ hy hx];simpa
theorem plateau (y x : ℝ) (h : 0<y) (k : y≤x) :
 x*min 1 (y/x)=y := by
 have g : 0<x := by linarith
 rw [min_eq_right ((div_le_iff₀ g).mpr (by linarith))]
 field_simp
theorem clipped (y x : ℝ) (h : 0<x) (k : x<y) :
 x*min 1 (y/x)<y := by rw [min_eq_left ((le_div_iff₀ h).mpr (by linarith)),mul_one];exact k
theorem ordered (x a b : ℝ) (h : x≤a) (e : a≤b) : x≤b := le_trans h e
theorem incompatible (x y u : ℝ) (h : x<u) (k : u≤y) : ¬(u≤x ↔ u≤y) := by
 intro e
 exact (not_le.mpr h) (e.mpr k)
theorem forecast (x y : ℝ) : 2*(x+y)-x=x+2*y := by ring
theorem delayed (x y : ℝ) : 2*(x+y)^2-x^2-(x+2*y)^2= -2*y^2 := by ring
theorem clock (x a b : ℝ) (h : a ≠ 0) (j : b ≠ 0) :
 x*a/(b*a)=x/b := by field_simp;ring
theorem echo (x a b : ℝ) (h : a ≠ 0) (j : b ≠ 0) :
 x*a/(2*(b*a))=x/(2*b) := by field_simp;ring
theorem dwell (x y t : ℝ) (h : t≠0) (j : 2*x=2*y+t) : x≠y := by intro e;apply h;linarith
theorem density (x y t : ℝ) (h : t≠0) : (x*t^4)*(y/t^4)=x*y := by field_simp;ring
theorem exchange (a b : ℝ) : a+(-a+b)=b := by ring
theorem enthalpy (p k t : ℝ) (h : 0<p) (g : 0≤k) : 0<p+k*t^2 := by positivity
theorem frame (a f x : ℝ) (h : a≠0) : (f*a^2)/a^2=x ↔ f=x := by
 rw [mul_div_cancel_right₀ _ (pow_ne_zero 2 h)]
theorem traceVariation (a b r : ℝ) (h : b= -a) :
 4*a+4*b+2*r=2*r := by linarith
theorem radiationLimit : 1/(1+(1:ℝ)/10/4)^2=1600/1681 := by norm_num
theorem matterLimit : 1/(1+5*((1:ℝ)/10)/3)^2=36/49 := by norm_num
theorem pulse (x y a : ℝ) : x*y*a^2=(x*a)*(y*a) := by ring
theorem passive (x y : ℝ) (h : 0≤x) (k : x<1) (g : y≤1) : x*y<1 := by nlinarith
theorem boson (n : ℝ) (h : n≥201/140-1) : 61/140≤n := by linarith
theorem charge (q p : ℝ) : q*p+q*(1-p)=q := by ring
theorem correlation (a b c : ℝ) : (a+b)*(a+c)-a*(a+b+c)=b*c := by ring
theorem shear (d x : ℝ) : (1+d*x)*(1-d*x)=1-d^2*x^2 := by ring
theorem cone (p q d : ℝ) (h : 0<d) (g : p+d<q-d)
 (k : |p-q|≤d) : False := by have := (abs_le.mp k).1; linarith
theorem compressed (u v s : ℝ) (hs : s≠0) (h : v≠0) :
 (s*u)/(s*v)=u/v := by field_simp;ring
end W365
#print axioms W365.residual
#print axioms W365.response
#print axioms W365.noise
#print axioms W365.clamp
#print axioms W365.sharp
#print axioms W365.varianceCap
#print axioms W365.flatBudget
#print axioms W365.twoLag
#print axioms W365.twoBound
#print axioms W365.second
#print axioms W365.step
#print axioms W365.truncated
#print axioms W365.selection
#print axioms W365.support
#print axioms W365.plateau
#print axioms W365.clipped
#print axioms W365.ordered
#print axioms W365.incompatible
#print axioms W365.forecast
#print axioms W365.delayed
#print axioms W365.clock
#print axioms W365.echo
#print axioms W365.dwell
#print axioms W365.density
#print axioms W365.exchange
#print axioms W365.enthalpy
#print axioms W365.frame
#print axioms W365.traceVariation
#print axioms W365.radiationLimit
#print axioms W365.matterLimit
#print axioms W365.pulse
#print axioms W365.passive
#print axioms W365.boson
#print axioms W365.charge
#print axioms W365.correlation
#print axioms W365.shear
#print axioms W365.cone
#print axioms W365.compressed
namespace W365
theorem intervention (x p w m : ℝ) (h : 0≤(x-p)*(w*p-m)) :
 w*(x-p)^2 ≤ (w*x^2-2*m*x)-(w*p^2-2*m*p) := by nlinarith
theorem optimum (x w m : ℝ) (h : x≤1) (k : 0<w) :
 0≤(x-min 1 (m/w))*(w*min 1 (m/w)-m) := by
 by_cases r : w ≤ m
 · rw [min_eq_left ((le_div_iff₀ k).mpr (by linarith))]
   exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
 rw [min_eq_right ((div_le_iff₀ k).mpr (by linarith)),mul_div_cancel₀ _ k.ne']
 simp
theorem insert (b d a c l m : ℝ) (h : l*d=c-b*l) :
 l*d+(l+1)*b-2*m*a=b+c-2*m*a := by linarith
theorem identifiable (x p w : ℝ) (h : 0<w) (k : w*(x-p)^2≤0) : x=p := by
 by_contra ne
 have hh := mul_pos h (sq_pos_of_ne_zero (sub_ne_zero.mpr ne))
 linarith
end W365
#print axioms W365.intervention
#print axioms W365.optimum
#print axioms W365.insert
#print axioms W365.identifiable
namespace W365
theorem flatTrip (d x y : ℝ) (h : x=d) (g : y=d) : (x+y)/2=d := by linarith
theorem gap (d x y e : ℝ) (hx : d ≤ x) (hy : d ≤ y)
 (gx : x ≤ d+e) (gy : y ≤ d+e) : |(x+y)/2-d| ≤ e := by
 rw [abs_le]
 constructor <;> linarith
theorem convergence (d : ℝ) (x y : ℕ → ℝ)
 (hx : Filter.Tendsto x Filter.atTop (nhds d))
 (hy : Filter.Tendsto y Filter.atTop (nhds d)) :
 Filter.Tendsto (fun n => (x n + y n)/2) Filter.atTop (nhds d) := by
 have t := (hx.add hy).div_const (2:ℝ)
 rw [show (d+d)/2=d by ring] at t
 exact t
theorem exchangeWard (d q v l : ℝ) (h : d=l+q*v) :
 d-q*v=l := by linarith
theorem attraction (G M r : ℝ) (g : 0<G) (m : 0<M) (k : 0<r) :
 -(G*M/r)<0 ∧ -(G*M/r^2)<0 := by constructor <;> apply neg_neg_of_pos <;> positivity
theorem dustNEC (ρ k : ℝ) (h : 0<ρ) (s : k ≠ 0) : 0<ρ*k^2 :=
 mul_pos h (sq_pos_of_ne_zero s)
theorem vacuumCounter (ρ p : ℝ) (h : 0<ρ) (g : p= -ρ) :
 ρ+p=0 ∧ ρ+3*p<0 := by constructor <;> linarith
theorem passiveClock (x y : ℝ) (p : 0<x) (q : 0<y) :
 x+y>0 := add_pos p q
end W365
#print axioms W365.flatTrip
#print axioms W365.gap
#print axioms W365.convergence
#print axioms W365.exchangeWard
#print axioms W365.attraction
#print axioms W365.dustNEC
#print axioms W365.vacuumCounter
#print axioms W365.passiveClock
namespace W365
theorem stable (m t u d : ℝ) (hm : 1 ≤ m) (ht : 0 ≤ t) (hb : t*m ≤ 1)
 (hu : 0 ≤ u) (hj : u ≤ 1) (hd : 0 ≤ d) (hl : d ≤ m+u) :
 0 ≤ t*u*(1-t*d/(1+t*u)) ∧ t*u*(1-t*d/(1+t*u)) ≤ t*u ∧ t*u ≤ 1 := by
 have t1 : t ≤ 1 := by nlinarith
 have w0 := mul_nonneg ht hu
 have den : 0 < 1+t*u := by linarith
 have p : t*d/(1+t*u) ≤ 1 := by
   rw [div_le_iff₀ den]
   nlinarith [mul_le_mul_of_nonneg_left hl ht]
 have q : 0 ≤ t*d/(1+t*u) := div_nonneg (mul_nonneg ht hd) den.le
 exact ⟨mul_nonneg w0 (by linarith),by nlinarith [mul_nonneg w0 q],by nlinarith⟩

theorem unstable (t u d : ℝ) (h : 0<t) (k : 0<u) (g : 1+t*u<t*d) :
 t*u*(1-t*d/(1+t*u)) < 0 := by
 have p : 0 < 1+t*u := by positivity
 have q : 1 < t*d/(1+t*u) := (lt_div_iff₀ p).mpr (by linarith)
 exact mul_neg_of_pos_of_neg (mul_pos h k) (by linarith)
theorem positiveSlope (s u d : ℝ) (hs : 0<s) (hu : 0<u)
 (hd : 0 ≤ d) (h : 0 < 1-s*u) : -s*u-s^2*u*d/(1-s*u)<0 := by
 have p : 0 ≤ s^2*u*d/(1-s*u) := by positivity
 have q : 0 < s*u := mul_pos hs hu
 linarith
theorem pressureBudget (s w l v u : ℝ) (h : w= -s*u) (g : u^2 ≤ l*v) :
 w^2 ≤ s^2*l*v := by
 rw [h]
 nlinarith [mul_le_mul_of_nonneg_left g (sq_nonneg s)]
theorem smallLimit (t m : ℝ) (h : 1 < t*m) :
 ∃ ε : ℝ, 0 < ε ∧ 1+t*ε<t*(m-ε) := by
 by_cases p : t ≤ 0
 · exact ⟨1,by norm_num,by nlinarith⟩
 have ht : 0<t := by linarith
 refine ⟨(t*m-1)/(4*t), div_pos (by linarith) (by positivity), ?_⟩
 have q : t*((t*m-1)/(4*t))=(t*m-1)/4 := by field_simp;ring
 rw [mul_sub, q]
 linarith
theorem lossOfDominance (r : ℝ) (h : r < 1/4) : 1 < 4/3*(1-r) := by linarith
end W365
#print axioms W365.stable
#print axioms W365.unstable
#print axioms W365.positiveSlope
#print axioms W365.pressureBudget
#print axioms W365.smallLimit
#print axioms W365.lossOfDominance
