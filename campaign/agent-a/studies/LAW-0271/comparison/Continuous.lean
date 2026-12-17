import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Topology.Order.Compact
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- A local derivative via continuous extension of the divided difference. -/
namespace Release
open Set Filter Topology

def Der (f : ℝ → ℝ) (t d : ℝ) : Prop :=
  ∃ k : ℝ → ℝ, ContinuousAt k t ∧ k t = d ∧ ∀ y, f y - f t = (y-t)*k y

variable {t u v : ℝ} {f g : ℝ → ℝ}

theorem Der.cont (F : Der f t u) : ContinuousAt f t := by
  obtain ⟨k,h,_,p⟩ := F
  have e : f = fun y => f t + (y-t)*k y := by
    funext y
    linarith [p y]
  have c : ContinuousAt (fun y => f t + (y-t)*k y) t :=
    continuousAt_const.add ((continuousAt_id.sub continuousAt_const).mul h)
  exact e.symm ▸ c

theorem Der.add (F : Der f t u) (G : Der g t v) :
    Der (fun y => f y + g y) t (u+v) := by
  obtain ⟨k,h,a,p⟩ := F
  obtain ⟨l,i,b,q⟩ := G
  refine ⟨fun y => k y + l y, h.add i, by simp [a,b], ?_⟩
  intro y
  linear_combination p y + q y

theorem Der.mul (F : Der f t u) (G : Der g t v) :
    Der (fun y => f y * g y) t (u*g t+f t*v) := by
  have cg := G.cont
  obtain ⟨k,h,a,p⟩ := F
  obtain ⟨l,i,b,q⟩ := G
  refine ⟨fun y => k y*g y + f t*l y, (h.mul cg).add (continuousAt_const.mul i),
    by simp [a,b], ?_⟩
  intro y
  linear_combination g y * p y + f t * q y

theorem Der.scale (F : Der f t u) (c : ℝ) :
    Der (fun y => c*f y) t (c*u) := by
  obtain ⟨k,h,a,p⟩ := F
  refine ⟨fun y => c*k y, continuousAt_const.mul h, by simp [a], ?_⟩
  intro y
  linear_combination c * p y

theorem line (t : ℝ) : Der (fun y => y) t 1 :=
  ⟨fun _ => 1, continuousAt_const, rfl, by intro y; ring⟩

-- On any compact segment, a function with positive local slopes
-- takes its maximum at the right endpoint.
theorem increasing {a b : ℝ} (ab : a≤b)
    (D : ∀ t ∈ Icc a b, ∃ d, Der f t d ∧ 0 < d) : f a ≤ f b := by
  have c : ContinuousOn f (Icc a b) := by
    intro t ht
    obtain ⟨d,p,_⟩ := D t ht
    exact p.cont.continuousWithinAt
  obtain ⟨t,ht,m⟩ := isCompact_Icc.exists_isMaxOn (nonempty_Icc.mpr ab) c
  by_cases e : t=b
  · subst t
    exact m (left_mem_Icc.mpr ab)
  obtain ⟨_,⟨k,h,rfl,p⟩,pos⟩ := D t ht
  have kpos : {y | 0 < k y} ∈ 𝓝 t :=
    continuousAt_const.eventually_lt h pos
  obtain ⟨l,r,tr,sub⟩ := mem_nhds_iff_exists_Ioo_subset.mp kpos
  obtain ⟨y,ty,yr⟩ := exists_between (lt_min tr.2 (lt_of_le_of_ne ht.2 e))
  have ym : y ∈ Icc a b := ⟨le_trans ht.1 ty.le, (lt_min_iff.mp yr).2.le⟩
  have ky : 0 < k y := sub ⟨lt_trans tr.1 ty,(lt_min_iff.mp yr).1⟩
  have hy : f y ≤ f t := m ym
  linarith [p y,mul_pos (sub_pos.mpr ty) ky]

theorem compare {a b : ℝ} (ab : a≤b)
    (D : ∀ t ∈ Icc a b, ∃ d, Der f t d ∧ 0 ≤ d) : f a ≤ f b := by
  rcases ab.eq_or_lt with e|lt
  · exact le_of_eq (congrArg f e)
  by_contra! bad
  let c := (f a - f b) / (2*(b-a))
  have cp : 0<c := div_pos (by linarith) (by linarith)
  have inc : f a + c*a ≤ f b + c*b := by
    apply increasing (f:=fun x => f x+c*x) ab
    intro t ht
    obtain ⟨d,p,w⟩ := D t ht
    exact ⟨_,p.add ((line t).scale c), by linarith⟩
  have eq : c*(2*(b-a))=f a-f b := div_mul_cancel₀ _ (by linarith)
  linarith

-- The comparison function W(t)=exp(-γt) is specified by its local
-- initial value problem. No monotonicity or integrating factor is assumed.
structure Profile (W : ℝ → ℝ) (γ : ℝ) : Prop where
  start : W 0 = 1
  pos : ∀ y, 0 < W y
  rate : ∀ y, Der W y (-γ*W y)

variable {W h x U : ℝ → ℝ} {γ T J : ℝ}

theorem Profile.reverse (p : Profile W γ) (t : ℝ) :
    Der (fun y => W (-y)) t (γ*W (-t)) := by
  obtain ⟨k,hk,eq,w⟩ := p.rate (-t)
  refine ⟨fun y => -k (-y), (hk.comp (f:=fun y => -y) continuousAt_id.neg).neg, ?_, ?_⟩
  · simp [eq]
  · intro y
    linear_combination w (-y)

theorem Profile.unit (p : Profile W γ) (time : 0≤T) : W T*W (-T)=1 := by
  have calcD (t : ℝ) : Der (fun y => W y * W (-y)) t 0 := by
    have d := (p.rate t).mul (p.reverse t)
    rw [show -γ * W t * W (-t)+W t*(γ*W (-t))=0 by ring] at d
    exact d
  have a := compare (f:=fun y => W y * W (-y)) time
    (fun t _ => ⟨_,calcD t,le_rfl⟩)
  have b := compare (f:=fun y => -1*(W y * W (-y))) time
    (fun t _ => ⟨_,(calcD t).scale (-1),by norm_num⟩)
  simp only [neg_zero, p.start] at a b
  linarith

-- U is the actual squared comoving survival ratio. Positive injection
-- and arbitrary time dependence in its loss are allowed.
structure History (h x U : ℝ → ℝ) (γ J T : ℝ) : Prop where
  time : 0 ≤ T
  start : h 0 = 1
  origin : x 0 = 0
  fresh : U 0 = 1
  pos : ∀ t ∈ Icc 0 T, 0 < h t
  clock : ∀ t ∈ Icc 0 T, Der x t (h t)
  loss : ∀ t ∈ Icc 0 T, ∃ u, Der U t u ∧ -γ*U t ≤ u
  stress : ∀ t ∈ Icc 0 T, ∃ v, Der h t v ∧ J^2*U t ≤ 4*(h t)^2*v

theorem survive (s : History h x U γ J T) (p : Profile W γ)
    {a : ℝ} (ha : a ∈ Icc 0 T) : W a ≤ U a := by
  have c : U 0 * W (-0) ≤ U a * W (-a) := by
    apply compare (f:=fun y => U y * W (-y)) ha.1
    intro t ht
    obtain ⟨d,r,rate⟩ := s.loss t ⟨ht.1,le_trans ht.2 ha.2⟩
    refine ⟨_,r.mul (p.reverse t),?_⟩
    have b := mul_le_mul_of_nonneg_right rate (p.pos (-t)).le
    linarith
  simp only [neg_zero, p.start, s.fresh] at c
  apply le_of_mul_le_mul_right _ (p.pos (-a))
  rw [p.unit ha.1]
  linarith

theorem expansion (s : History h x U γ J T) (p : Profile W γ)
    {a b : ℝ} (lo : 0≤a) (ab : a≤b) (hi : b≤T) : h a ≤ h b := by
  apply compare ab
  intro t ht
  have z : t ∈ Icc 0 T := ⟨le_trans lo ht.1, le_trans ht.2 hi⟩
  obtain ⟨v,q,r⟩ := s.stress t z
  have u := lt_of_lt_of_le (p.pos t) (survive s p z)
  have hp := s.pos t z
  refine ⟨v,q,?_⟩
  apply nonneg_of_mul_nonneg_right _ (show 0<4*(h t)^2 by positivity)
  exact le_trans (by positivity) r

theorem monotone (s : History h x U γ J T) (p : Profile W γ) (g : 0<γ)
    {a b : ℝ} (lo : 0≤a) (ab : a≤b) (hi : b≤T) :
    4*γ*(h a)^3 + 3*J^2*W a ≤ 4*γ*(h b)^3 + 3*J^2*W b := by
  apply compare (f:=fun y => 4*γ*(h y)^3 + 3*J^2*W y) ab
  intro t ht
  have z : t ∈ Icc 0 T := ⟨le_trans lo ht.1, le_trans ht.2 hi⟩
  obtain ⟨v,q,r⟩ := s.stress t z
  have d := (((q.mul q).mul q).scale (4*γ)).add ((p.rate t).scale (3*J^2))
  simp only [←pow_two,←pow_succ] at d
  refine ⟨_,d,?_⟩
  linear_combination 3*γ*r + 3*γ*J^2*(survive s p z)

theorem slow (s : History h x U γ J T) (p : Profile W γ)
    (cap : h T ≤ 2) : x T ≤ 2*T := by
  have d : 2*0 + -1*x 0 ≤ 2*T + -1*x T := by
    apply compare (f:=fun y => 2*y + -1*x y) s.time
    intro t ht
    refine ⟨_,((line t).scale 2).add ((s.clock t ht).scale (-1)),?_⟩
    have tcap := le_trans (expansion s p ht.1 ht.2 le_rfl) cap
    linarith
  rw [s.origin] at d
  linarith

theorem decays (p : Profile W γ) (g : 0<γ)
    {a b : ℝ} (ab : a≤b) : W b ≤ W a := by
  have d : -1*W a ≤ -1*W b := by
    apply compare (f:=fun y => -1*W y) ab
    intro t _
    refine ⟨_,(p.rate t).scale (-1),?_⟩
    linarith [mul_pos g (p.pos t)]
  linarith

noncomputable def floorTerm (W : ℝ → ℝ) (γ J X : ℝ) :=
  1 + (3*J^2*(1-W (X/2))) / (4*γ)

theorem comparison (s : History h x U γ J T) (p : Profile W γ)
    (g : 0<γ) {X : ℝ} (release : X ≤ x T) :
    4 ≤ (h T)^2 ∨ floorTerm W γ J X ≤ (h T)^3 := by
  by_cases big : 2 ≤ h T
  · left
    nlinarith
  right
  have tm := le_trans release (slow s p (not_le.mp big).le)
  have tail := decays p g (show X/2≤T by linarith)
  have inc := monotone s p g le_rfl s.time le_rfl
  rw [s.start,p.start] at inc
  unfold floorTerm
  rw [add_comm, ← le_sub_iff_add_le, div_le_iff₀ (by positivity : (0:ℝ)<4*γ)]
  linear_combination inc + 3*J^2*tail

-- Only these scalar properties of natural log are needed.
structure LogRule (L : ℝ → ℝ) : Prop where
  mono : ∀ {a b : ℝ}, 0<a → a≤b → L a≤L b
  sq : ∀ y, 0<y → L (y^2)=2*L y
  cube : ∀ y, 0<y → L (y^3)=3*L y

theorem shift (s : History h x U γ J T) (p : Profile W γ)
    (g : 0<γ) {X : ℝ} (xpos : 0≤X) (release : X ≤ x T)
    {L : ℝ → ℝ} (logarithm : LogRule L) :
    min (L 4 / 4) (L (floorTerm W γ J X) / 6) ≤ L ((h T)^2) / 4 := by
  rcases comparison s p g release with high|low
  · apply le_trans (min_le_left _ _)
    exact div_le_div_of_nonneg_right (logarithm.mono (by norm_num) high) (by norm_num)
  apply le_trans (min_le_right _ _)
  have below : W (X/2) ≤ 1 := by
    rw [←p.start]
    exact decays p g (by linarith)
  have positive : 0 < floorTerm W γ J X := by
    unfold floorTerm
    have : 0 ≤ 1-W (X/2) := sub_nonneg.mpr below
    positivity
  have finalPos := s.pos T ⟨s.time,le_rfl⟩
  have l := logarithm.mono positive low
  rw [logarithm.cube _ finalPos] at l
  rw [logarithm.sq _ finalPos]
  linarith

-- The specified drop rho_i/rho_release=5*10^7 means
-- (x(T)+1)^2 = (5*10^7) S(T). This gives the parent's X=84²−1.
theorem releaseTime (s : History h x U γ J T) (p : Profile W γ)
    (density : (x T + 1)^2 = 50000000 * (h T)^2) : 7055 ≤ x T := by
  have initial := expansion s p le_rfl s.time le_rfl
  rw [s.start] at initial
  have advance : x 0 ≤ x T := by
    apply increasing s.time
    exact fun t ht => ⟨_,s.clock t ht,s.pos t ht⟩
  rw [s.origin] at advance
  by_contra! tooEarly
  have hs : 1 ≤ (h T)^2 := by nlinarith
  nlinarith [mul_pos (sub_pos.mpr tooEarly) (by linarith : 0 < x T + 7057)]

-- Collapse the entropy and radiation constraints onto their common factor.
theorem entropy {A D Z V b : ℝ} (a : 0<A) (d : 0≤D)
    (z : 0<b) (gas : b≤Z) (vis : 0≤V)
    (radiation : A*(1-V)≤D*Z*V) : b*A/(A+D*b) ≤ Z*V := by
  rw [div_le_iff₀ (by positivity : 0<A+D*b)]
  linear_combination b*radiation + A*V*gas

theorem mapped (s : History h x U γ J T) (p : Profile W γ)
    (g : 0<γ) (density : (x T + 1)^2 = 50000000 * (h T)^2)
    {L : ℝ → ℝ} (logarithm : LogRule L)
    {A D Z V b pre : ℝ} (a : 0<A) (d : 0≤D)
    (z : 0<b) (gas : b≤Z) (vis : 0≤V)
    (radiation : A*(1-V)≤D*Z*V) (prelude : 0≤pre) :
    min (L 4 / 4) (L (floorTerm W γ J 7055) / 6) + L (b*A/(A+D*b)) / 4 ≤
      pre + L ((h T)^2)/4 + L (Z*V)/4 := by
  have m := shift s p g (by norm_num) (releaseTime s p density) logarithm
  have n := logarithm.mono (by positivity : 0<b*A/(A+D*b)) (entropy a d z gas vis radiation)
  linarith
end Release
#print axioms Release.Der.cont
#print axioms Release.Der.add
#print axioms Release.Der.mul
#print axioms Release.Der.scale
#print axioms Release.line
#print axioms Release.increasing
#print axioms Release.compare
#print axioms Release.Profile.reverse
#print axioms Release.Profile.unit
#print axioms Release.survive
#print axioms Release.expansion
#print axioms Release.monotone
#print axioms Release.slow
#print axioms Release.decays
#print axioms Release.comparison
#print axioms Release.shift
#print axioms Release.releaseTime
#print axioms Release.entropy
#print axioms Release.mapped
