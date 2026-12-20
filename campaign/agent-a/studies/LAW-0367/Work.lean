import Mathlib
noncomputable section
namespace W367
open Real

section
variable {A : Type} [Ring A]
theorem pinching (H P : A) :
 P*H*P + (1-P)*H*(1-P)-H = 2*P*H*P-P*H-H*P := by noncomm_ring
theorem commutator (H P : A) (h : P*P=P) :
 P*(H*P-P*H)-(H*P-P*H)*P = P*H*P + (1-P)*H*(1-P)-H := by
 rw [pinching,mul_sub,sub_mul,← mul_assoc P P H,mul_assoc H P P,h]
 noncomm_ring
theorem idempotent (P : A) (h : P*P=P) : (1-P)*(1-P)=1-P := by
 rw [sub_mul,mul_sub P,one_mul,mul_one,h,sub_self,sub_zero]
end

theorem hyperbolic (x : ℝ) (hx : 0<x) : 2*x ≤ exp x-exp (-x) := by
 let f := fun t : ℝ => exp t-exp (-t)
 let d := fun t : ℝ => exp t + exp (-t)
 have h : ∀ t, HasDerivAt f (d t) t := by
   intro t
   convert (Real.hasDerivAt_exp t).sub (Real.hasDerivAt_exp (-t) |>.comp t (hasDerivAt_id' t).neg) using 1
   simp [d]
 obtain ⟨c,_,he⟩ := exists_hasDerivAt_eq_slope f d hx
   (fun t _ => (h t).continuousAt.continuousWithinAt) (fun t _ => h t)
 have m : exp c * exp (-c) = 1 := by rw [← exp_add]; simp
 have ge : 2 ≤ d c := by
   unfold d
   nlinarith [sq_nonneg (exp c-exp (-c)),exp_pos c,exp_pos (-c)]
 rw [he] at ge
 simp [f] at ge
 exact (le_div_iff₀ hx).mp ge

theorem ratio (r x : ℝ) (hr : 0<r) (hx : 0<x) (h : 2*x*r ≤ r^2-1) :
 1 ≤ (2*(r-1)/(x*(r+1)))*(1+x*(r-1)/(2*(r+1))) := by
 field_simp
 rw [le_div_iff₀ (by positivity)]
 nlinarith
theorem thermal (x : ℝ) (hx : 0<x) :
 1 ≤ (2*(exp x-1)/(x*(exp x+1)))*(1+x*(exp x-1)/(2*(exp x+1))) := by
 apply ratio _ _ (exp_pos x) hx
 have q := mul_le_mul_of_nonneg_right (hyperbolic x hx) (exp_pos x).le
 have m : exp x * exp (-x) = 1 := by rw [← exp_add];simp
 nlinarith

variable {ι : Type} [Fintype ι]
theorem tangent (k w a : ℝ) (hk : 0<k) (h : 1≤k*(1+w)) :
 2*a ≤ (1+w)+a^2*k := by
 apply le_of_mul_le_mul_right _ hk
 nlinarith only [h,sq_nonneg (a*k-1)]
theorem combine (v k w : ι → ℝ) (hv : ∀ i,0≤v i) (hk : ∀ i,0<k i)
 (h : ∀ i, 1≤k i*(1+w i)) (a : ℝ) :
 2*a*(∑ i,v i) ≤ (∑ i,v i)+(∑ i,v i*w i)+a^2*(∑ i,v i*k i) := by
 rw [Finset.mul_sum,Finset.mul_sum,← Finset.sum_add_distrib,← Finset.sum_add_distrib]
 apply Finset.sum_le_sum
 intro i _
 have z := mul_le_mul_of_nonneg_left (tangent _ _ a (hk i) (h i)) (hv i)
 linarith
theorem aggregate (V K W : ℝ) (hp : 0<K)
 (h : ∀ a : ℝ,2*a*V≤V+W+a^2*K) : V^2≤K*(V+W) := by
 have z := h (V/K)
 have q := mul_le_mul_of_nonneg_right z hp.le
 have j : 2*(V/K)*V*K = 2*V^2 := by field_simp;ring
 have l : (V+W+(V/K)^2*K)*K=(V+W)*K+V^2 := by field_simp;ring
 rw [j,l] at q
 nlinarith
theorem spectralBudget (v k w : ι → ℝ) (hv : ∀ i,0≤v i) (hk : ∀ i,0<k i)
 (h : ∀ i, 1≤k i*(1+w i)) (hp : 0<∑ i,v i*k i) :
 (∑ i,v i)^2 ≤ (∑ i,v i*k i)*((∑ i,v i)+(∑ i,v i*w i)) :=
 aggregate _ _ _ hp (combine v k w hv hk h)
theorem floor (V K W b : ℝ) (v : 0<V) (h : V^2≤K*(V+W/4))
 (w : 0≤W) (s : K<b) : 4*V^2<b*(4*V+W) := by
 nlinarith only [h,mul_lt_mul_of_pos_right s (show 0<V+W/4 by linarith)]
theorem obstruction (V K W b : ℝ) (v : 0<V) (h : V^2≤K*(V+W/4))
 (w : 0≤W) (low : b*(4*V+W)≤4*V^2) : b≤K := by
 by_contra! z
 exact (not_lt_of_ge low) (floor _ _ _ _ v h w z)

theorem twoLevel (p z t : ℝ) (h : p=(1-t)/2+t*z) :
 p*(1-p)-z*(1-z)=(1-t^2)*(z-1/2)^2 := by rw [h];ring
theorem jump (z r : ℝ) :
 (z^2 + r^2-z = 0) ↔ r^2=z*(1-z) := by constructor <;> intro h <;> linarith
theorem positivityGap (r x y : ℝ) (hr : r>0) (hy : 0≤y) (h : y≤r)
 (e : y=r*x) : 0≤x ∧ x≤1 := by
 constructor
 · by_contra! q; nlinarith
 · by_contra! q; nlinarith
theorem absorption (x y z d : ℝ) :
 d*((y+2*z*(1-z)*(x-y))-y)=2*d*(x-y)*z*(1-z) := by ring
theorem oneGap (V R t D : ℝ) (ht : 0<t) (hd : 0<D) :
 V-R+2*t*R/D=V-(1-2*t/D)/(2*D*t)*(2*D*t*R) := by
 field_simp
 ring
theorem average (v r w : ι → ℝ) (c : ℝ) :
 ∑ i, w i*(v i-c*r i)=(∑ i,w i*v i)-c*(∑ i,w i*r i) := by
 rw [Finset.mul_sum,← Finset.sum_sub_distrib]
 apply Finset.sum_congr rfl
 intro i _
 ring
theorem heatPair (a b q : ℝ) :
 q*(1-(1-2*a)*(1-2*b))=2*q*(a+b)-4*q*a*b := by ring
theorem heatLoss (a b q : ℝ) (ha : 0<a) (hb : 0<b) (hq : 0<q) :
 q*(1-(1-2*a)*(1-2*b))<2*q*(a+b) := by
 rw [heatPair];exact sub_lt_self _ (by positivity)
theorem energy (n m e : ℤ) : (n+e-m)+m=n+e := by omega
theorem battery (a b q : ℝ) : (a-q)+(b+q)=a+b := by ring
theorem heatReturn (b x y : ℝ) : (b+x-y)-(x-y)=b := by ring
theorem gravity (m w r c : ℝ) :
 (m+w/c^2)/r^2-m/r^2=w/(r^2*c^2) := by simp only [div_eq_mul_inv,mul_inv];ring
theorem phase (a b h : ℝ) : (a+b)/h-a/h=b/h := by ring
theorem closure (x y c s : ℝ) (h : c^2+s^2=1) :
 (x*c-y*s)^2+(x*s+y*c)^2=x^2+y^2 := by linear_combination (x^2+y^2)*h

theorem reflected (d a : ℝ) :
 (d+a)^2=d^2 ↔ a=0 ∨ a= -2*d := by
 rw [← sub_eq_zero,show (d+a)^2-d^2=a*(a+2*d) by ring,mul_eq_zero,add_eq_zero_iff_eq_neg,neg_mul]
theorem static (B K V c x : ℝ) :
 B-K-(V+c*(1-x))=B-(V+c*(1-x))-K := by ring
theorem clamp (B K C : ℝ) : 0<B-K-C ↔ K<B-C := by constructor <;>intro h <;>linarith
theorem monotone (B K x y : ℝ) (h : x≤y) : B-K-y≤B-K-x := by linarith
theorem flux (n m i o : ℤ) (h : m=n+i-o) : m-n=i-o := by omega
theorem relabel (x y n : ℝ) : (x+n)-(y+n)=x-y := by ring
theorem shifted (a b c x y z : ℝ) :
 (x+a-(y+a))*(y+b-(z+b))*(z+c-(x+c))=(x-y)*(y-z)*(z-x) := by ring
theorem mixed (a b c : ℝ) : a*b*c-a*b*0-a*0*c-0*b*c=a*b*c := by ring
theorem cancelPair (a b c d : ℝ) : a-b-c+d-(a-b-c+d)=0 := by ring
theorem hold (p x y : ℝ) (h : p≠0) (e : p*x=p*y) : x=y := mul_left_cancel₀ h e
theorem perTick (p r x : ℝ) (h : 0<p) (q : p*r=x) : x/p=r := by
 rw [← q,mul_div_cancel_left₀ _ h.ne']
theorem dilation (s r t : ℝ) (h : s ≠ 0) : (s*r)*(t/s)=r*t := by field_simp;ring
theorem budgetWidth (a b k : ℕ) (h : a≤b+k) : a-b≤k := by omega
theorem antichain (a b k : ℕ) (h : k < min a b) : k<a ∧ k<b := lt_min_iff.mp h
theorem timeRatio (a b r : ℝ) (h : r≠0) : a*r/(b*r)=a/b := by
 rw [mul_div_mul_right _ _ h]
theorem pairParity (s q f j : ℝ) (e : j=s+q) (p : f=2*s+4*q) :
 j=s/2+f/4 := by linarith
theorem pairLower (s q f j : ℝ) (e : j=s+q) (p : f=2*s+4*q) (h : 0≤f) :
 s/2≤j := by linarith
theorem paritySharp (s q f j : ℝ) (e : j=s+q) (p : f=2*s+4*q) :
 j=s/2 ↔ f=0 := by constructor <;>intro h <;>linarith
theorem kick (c s w : ℝ) (h : c^2+s^2=1) :
 ((c-1)^2+s^2)*w/2=(1-c)*w := by linear_combination (w/2)*h
theorem phaseTrace (q p c s : ℝ) (h : c^2+s^2=1) :
 (q+p*c)^2+(p*s)^2=q^2+p^2+2*q*p*c := by linear_combination p^2*h
theorem frequency (w d t : ℝ) (h : d≠0) :
 d^2*(w/d^2*(1-t))=w*(1-t) := by field_simp
theorem shared (a b x y : ℝ) (h : a≠0) (j : b≠0) :
 x/a=y/b ↔ x*b=y*a := div_eq_div_iff h j
theorem traced (s j v b k : ℝ) (h : s/2≤j) (f : v^2≤k*(v+s/4))
 (hb : 0<b) (hc : k<b) (hv : 0<v) (hs : 0≤s) : 4*v^2<b*(4*v+2*j) := by
 nlinarith [floor v k s b hv f hs hc]
theorem edge (a b w : ℝ) : w*a^2+w*b^2-2*w*a*b=w*(a-b)^2 := by ring
theorem lineGauge (a b r : ℝ) : (a+r-(b+r))^2=(a-b)^2 := by ring
theorem pathTriangle (a b w : ℝ) (ha : 0<a) (hb : 0<b) (hw : w<0) :
 a+b+2*w<a+b ∧ w*a*b<0 := by
 constructor
 · linarith
 · exact mul_neg_of_neg_of_pos (mul_neg_of_neg_of_pos hw ha) hb
theorem ringDistance (i j L : ℝ) (hi : i<j) (hj : i+j<L) :
 i*(L-i)<j*(L-j) := by nlinarith [mul_pos (sub_pos.mpr hi) (sub_pos.mpr hj)]
theorem cycle (i L : ℝ) : (L-i)*(L-(L-i))=i*(L-i) := by ring
theorem charge (n m : ℤ) : n-1+(m+1)=n+m := by omega
theorem separation (a b c : ℝ) : (a+c)-(b+c)=a-b := by ring
theorem distinctThird (x y z a b c : ℝ) :
 (x-a)*(y-b)*(z-c)=x*y*z-a*y*z-x*b*z-x*y*c+a*b*z+x*b*c+a*y*c-a*b*c := by ring
theorem disjoint (x y h : ℝ) (p : x≠y) : x+h≠y+h := by exact fun e => p (add_right_cancel e)
theorem nonlinearHost (x y z : ℝ) : x+(z-x)=y+(z-y) := by ring
section
variable {A : Type} [Ring A]
def jetPower (P D : A) : ℕ → A
 | 0 => 0
 | n+1 => jetPower P D n * P + P^n * D
theorem stationaryPowers (pi0 P : A) (s : pi0*P=pi0) (n : ℕ) : pi0*P^n=pi0 := by
 induction n with
 | zero => simp
 | succ n ih => rw [pow_succ,← mul_assoc,ih,s]
theorem stationaryJet (pi0 P W D : A) (s : pi0*P=pi0) (h : W*P+pi0*D=W) (n : ℕ) :
 pi0 * jetPower P D n=W-W*P^n := by
 induction n with
 | zero => simp [jetPower]
 | succ n ih =>
   rw [jetPower,mul_add,← mul_assoc,ih,← mul_assoc,stationaryPowers pi0 P s,
     pow_succ,sub_mul,← mul_assoc]
   have v : pi0*D=W-W*P := (eq_sub_iff_add_eq).mpr (by rw [add_comm,h])
   rw [v]
   abel
theorem stepResponse (pi0 P W D : A) (s : pi0*P=pi0) (h : W*P+pi0*D=W)
 (readout : A →+ ℝ) (B β : ℝ) (C : ℕ → ℝ)
 (gibbs : ∀ n,readout (W*P^n)= -β*C n) (n : ℕ) :
 B+readout (pi0*jetPower P D n)=B-β*(C 0-C n) := by
 have u := gibbs 0
 simp only [pow_zero,mul_one] at u
 rw [stationaryJet pi0 P W D s h,map_sub,u,gibbs]
 ring
end
theorem cosStep (x : ℝ) : 0≤(Real.cos x)^2 ∧ (Real.cos x)^2≤1 := by
 constructor
 · positivity
 · nlinarith [Real.cos_le_one x,Real.neg_one_le_cos x]
theorem modeProduct {κ : Type} [Fintype κ] (x : κ → ℝ) :
 0≤∏ i,(Real.cos (x i))^2 ∧ (∏ i,(Real.cos (x i))^2)≤1 := by
 constructor
 · exact Finset.prod_nonneg (fun i _ => (cosStep (x i)).1)
 · exact Finset.prod_le_one (fun i _ => (cosStep (x i)).1) (fun i _ => (cosStep (x i)).2)
def spectrum (w z : ι → ℝ) (n : ℕ) := ∑ i,w i*z i^n
theorem positiveSpectrum (w z : ι → ℝ) (hw : ∀ i,0≤w i)
 (hz : ∀ i,0≤z i ∧ z i≤1) (n : ℕ) :
 0≤spectrum w z n ∧ spectrum w z (n+1)≤spectrum w z n := by
 constructor
 · exact Finset.sum_nonneg (fun i _ => mul_nonneg (hw i) (pow_nonneg (hz i).1 n))
 · apply Finset.sum_le_sum
   intro i _
   rw [pow_succ]
   exact mul_le_mul_of_nonneg_left (mul_le_of_le_one_right (pow_nonneg (hz i).1 n) (hz i).2) (hw i)
theorem walkCovariance {κ : Type} [Fintype κ] (x : ι → κ → ℝ)
 (w : ι → ℝ) (hw : ∀ i,0≤w i) (n : ℕ) :
 let C := spectrum w (fun i => ∏ j,(Real.cos (x i j))^2)
 0≤C n ∧ C (n+1)≤C n := by
 exact positiveSpectrum w _ hw (fun i => modeProduct (x i)) n
theorem reflectionAll (d a r c : ℝ) :
 c+r*(d+(-2*d-a))^2=c+r*(d+a)^2 ∧ d+(-2*d-a)= -(d+a) := by
 constructor <;> ring
theorem swapRules (v w : ι → ℝ) (σ : Equiv.Perm ι)
 (h : ∀ i,v i=w (σ i)) : ∑ i,v i=∑ i,w i := by
 simp_rw [h]
 exact Equiv.sum_comp σ w
theorem exteriorFail (x y : ℝ) (h : x=y) (p : y<0) : ¬ (x≤1.8*y ∧ 2.2*y≤x) := by
 rintro ⟨a,b⟩
 linarith
theorem varyingOrder (a b s t : ℝ) (h : a≠b) (g : s≠t) :
 s*a+(1-s)*b≠t*a+(1-t)*b := by
 intro eq
 apply mul_ne_zero (sub_ne_zero.mpr g) (sub_ne_zero.mpr h)
 linarith
theorem modeEnergy (a b r u : ℝ) : 0≤(a*r-b*u)^2 := by positivity
theorem carrier (k : ℕ) : (1:ℝ)/(k+1)≤1 := by
 exact div_le_self zero_le_one (by simp)
theorem groundKernel (a b : ℝ) : (b*a-a*b)^2=0 := by rw [mul_comm b a,sub_self];norm_num
theorem quenchPenalty (r s x : ℝ) :
 (x*r-1)^2+(x*s-1/2)^2=(r^2+s^2)*x^2-2*x*(r+s/2)+5/4 := by ring
theorem witnessSign (a x : ℝ) (ha : 0<a) (hx : 0<x) : -(a*x)<0 :=
 neg_neg_of_pos (mul_pos ha hx)
theorem ratioWindow (x y l u v w : ℝ) (hy : 0<y)
 (a : l≤x) (b : x≤u) (c : v≤y) (d : y≤w)
 (s : 1.8*w<l) (t : u<2.2*v) : 1.8<x/y ∧ x/y<2.2 := by
 rw [lt_div_iff₀ hy,div_lt_iff₀ hy]
 constructor <;> linarith
theorem sinRead (x y c s : ℝ) (h : c^2+s^2=1) :
 ((1+s)*x+c*y)^2 + (c*x+(1-s)*y)^2 =
 2*((1+s)*x^2+2*c*x*y+(1-s)*y^2) := by
 linear_combination (x^2+y^2)*h
theorem splitHeat (d k s c : ℝ) (h : c^2+s^2=1) :
 d*c^2/2+k^2/4=d*(1-s^2)/2+k^2/4 := by
 rw [show c^2=1-s^2 by linarith]
end W367
#print axioms W367.pinching
#print axioms W367.commutator
#print axioms W367.idempotent
#print axioms W367.hyperbolic
#print axioms W367.ratio
#print axioms W367.thermal
#print axioms W367.tangent
#print axioms W367.combine
#print axioms W367.aggregate
#print axioms W367.spectralBudget
#print axioms W367.floor
#print axioms W367.obstruction
#print axioms W367.twoLevel
#print axioms W367.jump
#print axioms W367.positivityGap
#print axioms W367.absorption
#print axioms W367.oneGap
#print axioms W367.average
#print axioms W367.heatPair
#print axioms W367.heatLoss
#print axioms W367.energy
#print axioms W367.battery
#print axioms W367.heatReturn
#print axioms W367.gravity
#print axioms W367.phase
#print axioms W367.closure
#print axioms W367.reflected
#print axioms W367.static
#print axioms W367.clamp
#print axioms W367.monotone
#print axioms W367.flux
#print axioms W367.relabel
#print axioms W367.shifted
#print axioms W367.mixed
#print axioms W367.cancelPair
#print axioms W367.hold
#print axioms W367.perTick
#print axioms W367.dilation
#print axioms W367.budgetWidth
#print axioms W367.antichain
#print axioms W367.timeRatio
#print axioms W367.pairParity
#print axioms W367.pairLower
#print axioms W367.paritySharp
#print axioms W367.kick
#print axioms W367.phaseTrace
#print axioms W367.frequency
#print axioms W367.shared
#print axioms W367.traced
#print axioms W367.edge
#print axioms W367.lineGauge
#print axioms W367.pathTriangle
#print axioms W367.ringDistance
#print axioms W367.cycle
#print axioms W367.charge
#print axioms W367.separation
#print axioms W367.distinctThird
#print axioms W367.disjoint
#print axioms W367.nonlinearHost
#print axioms W367.stationaryPowers
#print axioms W367.stationaryJet
#print axioms W367.stepResponse
#print axioms W367.cosStep
#print axioms W367.modeProduct
#print axioms W367.positiveSpectrum
#print axioms W367.walkCovariance
#print axioms W367.reflectionAll
#print axioms W367.swapRules
#print axioms W367.exteriorFail
#print axioms W367.varyingOrder
#print axioms W367.modeEnergy
#print axioms W367.carrier
#print axioms W367.groundKernel
#print axioms W367.quenchPenalty
#print axioms W367.witnessSign
#print axioms W367.ratioWindow
#print axioms W367.sinRead
#print axioms W367.splitHeat
