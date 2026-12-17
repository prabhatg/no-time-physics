import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Fintype.Card

namespace Middle
-- M01. x is a nonzero local pivot; H with the identity coordinate removed.
-- connected is the induction principle for all subsets containing the root.
theorem generator {I : Type} (root : I) (edge : I → I → Prop)
    (x H s G : I → ℝ) (J W : I → I → ℝ) (g₀ h₀ : ℝ)
    (connected : ∀ P : I → Prop, P root → (∀ i j, P i → edge i j → P j) → ∀ i, P i)
    (pivot : ∀ i, x i ≠ 0) (nonzero : ∀ i j, edge i j → J i j ≠ 0)
    (localRow : ∀ i, G i = s i * H i)
    (leftRow : ∀ i j, edge i j → x i * W i j = x i * (s i * J i j))
    (rightRow : ∀ i j, edge i j → x j * W i j = x j * (s j * J i j)) :
    ∃ a c : ℝ, g₀ = a*h₀+c ∧ (∀ i, G i = a*H i) ∧
      ∀ i j, edge i j → W i j = a*J i j := by
  have equal : ∀ i, s i = s root := by
    apply connected (fun i => s i = s root) rfl
    intro i j hi he
    have L := mul_left_cancel₀ (pivot i) (leftRow i j he)
    have R := mul_left_cancel₀ (pivot j) (rightRow i j he)
    exact (mul_right_cancel₀ (nonzero i j he) (R.symm.trans L)).trans hi
  refine ⟨s root, g₀-s root*h₀, by ring, ?_, ?_⟩
  · intro i
    rw [localRow i, equal i]
  · intro i j he
    rw [mul_left_cancel₀ (pivot i) (leftRow i j he), equal i]

-- M02. Spectral function of H is diagonal in the energy basis.
theorem extraSupport (a b x s c k : ℝ) (hk : k ≠ 0) (ha : x ≠ a) (hb : x ≠ b) :
    let F := fun e => s*e+c+k*(e-a)*(e-b)
    F a = s*a+c ∧ F b = s*b+c ∧ F x ≠ s*x+c := by
  dsimp
  refine ⟨by ring, by ring, ?_⟩
  intro h
  exact mul_ne_zero (mul_ne_zero hk (sub_ne_zero.mpr ha)) (sub_ne_zero.mpr hb)
    (add_eq_left.mp h)

-- M03. Every predictor of arrival plus hold must miss on one leg.
theorem radar (a b hold ε : ℝ) (gap : 2*ε < b-a) (f : ℝ → ℝ) :
    a+b = b+a ∧ (a+hold+ε < f (a+b) ∨ f (b+a) < b+hold-ε) := by
  rw [add_comm b a]
  refine ⟨rfl, ?_⟩
  by_cases h : a+hold+ε < f (a+b)
  · exact Or.inl h
  · exact Or.inr (by linarith)

-- M04. Equal transcripts; the probabilistic decoder can randomize.
theorem momentum {X R : Type} (read : X → R) (x y : X)
    (same : read x = read y) (predictPositive : R → ℝ) :
    predictPositive (read x) + (1 - predictPositive (read y)) = 1 ∧
    (predictPositive (read x) ≤ 1/2 ∨ 1 - predictPositive (read y) ≤ 1/2) := by
  rw [same]
  constructor
  · ring
  · by_cases h : predictPositive (read y) ≤ 1/2
    · exact Or.inl h
    · exact Or.inr (by linarith)

-- M05. Constitutive test at a nonzero purely electric background.
theorem magnetic (x hx hxx hz beta : ℝ) (nx : x ≠ 0)
    (parity : hz = 0) (stress : hx*beta-hz^2=1)
    (speed : (hx+2*x*hxx)*beta=1) : hx*beta=1 ∧ hxx=0 := by
  rw [parity, zero_pow (by decide : 2 ≠ 0), sub_zero] at stress
  refine ⟨stress, ?_⟩
  have nb : beta ≠ 0 := by intro b; rw [b,mul_zero] at stress; norm_num at stress
  have h := mul_right_cancel₀ nb (speed.trans stress.symm)
  exact (mul_eq_zero.mp (add_eq_left.mp h)).resolve_left (mul_ne_zero (by norm_num) nx)

-- M06. Arbitrary calibrated modal decomposition, in reconstructed coordinates.
theorem inertia {I V : Type} (C : ℝ) (v F : I → ℝ)
    (R : (I → ℝ) → V) (S gainKinv : V)
    (drive : ∀ i, F i ≠ 0)
    (coast : ∀ i, (v i-C)*F i=0)
    (modes : S=R v) (inv : gainKinv=R (fun _ => C)) :
    v = (fun _ => C) ∧ S=gainKinv := by
  have he : v = fun _ => C := by
    funext i
    exact sub_eq_zero.mp ((mul_eq_zero.mp (coast i)).resolve_right (drive i))
  exact ⟨he, by rw [modes,he,inv]⟩

-- M07. Mixed derivative maximum attained away from the corner,
-- or interpreted as the limit along a fixed ray. d is the action error.
theorem cone (a b r p q M A B d : ℝ) (positive : 0 < a-b)
    (nonneg : 0 ≤ M)
    (peak : r = M ∨ r = -M) (mixed : 2*(a-b)*r=q-p)
    (p1 : b*M ≤ p) (p2 : p ≤ -b*M) (q1 : -a*M ≤ q) (q2 : q ≤ a*M)
    (error : -A*B*M ≤ d ∧ d ≤ A*B*M) : M=0 ∧ d=0 := by
  have zero : M=0 := by
    by_contra ne
    have pos := mul_pos positive (lt_of_le_of_ne nonneg (Ne.symm ne))
    rcases peak with h|h <;> rw [h] at mixed <;> linarith
  rw [zero] at error
  exact ⟨zero, by simpa using le_antisymm error.2 (by simpa using error.1)⟩

-- M08. Distinct scalar copies in the spinor decomposition each supply
-- a distinct spin-three state label. j is twice the spectator spin.
theorem spin {I : Type} [Fintype I] (j : I → ℕ) (upper : ℕ)
    (copies : ∀ i, j i ≤ 3 ∧ 3 ≤ j i)
    (maxSpin : ∀ i, j i + 3 ≤ 2*upper) :
    (∀ i, j i + 3 = 6) ∧ (upper ≤ 2 → Fintype.card I = 0) := by
  constructor
  · intro i
    have := copies i
    omega
  · intro h
    apply Fintype.card_eq_zero_iff.mpr
    exact ⟨fun i => by have := copies i; have := maxSpin i; omega⟩

-- M09. Rank bounds along the specific simultaneous 0111 branch.
theorem excess (l q u : ℕ) (hl : l ≤ 2) (hq : q ≤ 1) (hu : u ≤ 1) :
    10 ≤ (6-l)+(4-q)+(4-u) ∧ 3 ≤ 4-q ∧ 3 ≤ 4-u := by omega

-- M10. Seven candidate rows. Any stable candidate must inject into nine
-- characters. At most k of the five distinct charged slots can be removed.
theorem mirror (k covered charged : ℕ)
    (row : k = 18 ∨ k = 11 ∨ k = 4 ∨ k = 1 ∨ k = 10)
    (stable : k ≤ 9) (cover : covered ≤ k)
    (slots : charged+covered ≥ 5) :
    charged ≥ 1 ∧ (k=1 → charged ≥ 4) := by omega

-- M11. i,j denote relative logarithmic drifts, L and R the force ratio
-- on i and reciprocal ratio on j. This closure does not divide by i-j.
theorem sources (K i j L R : ℝ) (den : K+i*j ≠ 0)
    (left : L*(K+i*j)=K+i^2) (right : R*(K+i*j)=K+j^2) :
    K*(L-2+R)^2=(i-j)^2*(L*R-1) := by
  apply mul_right_cancel₀ (pow_ne_zero 2 den)
  calc
    _ = K*(L*(K+i*j)-2*(K+i*j)+R*(K+i*j))^2 := by ring
    _ = (i-j)^2*((L*(K+i*j))*(R*(K+i*j))-(K+i*j)^2) := by rw [left,right]; ring
    _ = _ := by ring

-- M12. Same cone geometry and expected retained count. Even within the
-- restricted centered mark ansatz the vacuum variance can differ.
theorem marks (V n e s : ℝ) (v : 0<V) (d : 0<n) (p : 0<e) (m : s ≠ 0) :
    (2*n)*V*(e/2)=n*V*e ∧ (2*n)*s^2/V > n*s^2/V ∧ 0<e/2 := by
  refine ⟨by ring, div_lt_div_of_pos_right ?_ v, by linarith⟩
  nlinarith [mul_pos d (sq_pos_of_ne_zero m)]

-- M13. Conservation forces a heat trace for a downward jump.
theorem heat (J w R V P : ℝ) (hj : J>0) (hr : R≥0)
    (rho : J=V+R) (press : 3*P=R-3*V) (eos : P=J*w) :
    -1 ≤ w ∧ (w = -1 ↔ R = 0) := by
  have h : 3*J*(1+w)=4*R := by linarith
  constructor
  · by_contra! small
    linarith [mul_neg_of_pos_of_neg hj (show 1+w<0 by linarith)]
  · constructor
    · intro z; rw [z] at h; linarith
    · intro z; rw [z] at h
      have h1 : J*(1+w)=0 := by linarith
      have := (mul_eq_zero.mp h1).resolve_left hj.ne'
      linarith

-- M14. A two-source test eliminates the scalar fraction.
theorem radiation (q L B R : ℝ) (positive : q ≤ 1)
    (delay : L = 1-q) (power : 6*B=6-5*q)
    (visibility : R*(6-5*q)=15*q) :
    2*B*R=5*(1-L) ∧ (R=0 ↔ L=1) := by
  constructor
  · linarith [congrArg (fun e : ℝ => e*R) power]
  · constructor
    · intro z; rw [z] at visibility; linarith
    · intro z
      apply (mul_eq_zero.mp (show R*(6-5*q)=0 by linarith)).resolve_right
      linarith

-- M15. Sharp coherent sign score with a four-level reference. phi=2*cos(pi/5).
theorem reference (a b c d phi : ℝ) (pp : 0<phi) (gold : phi^2=phi+1)
    (norm : a^2+b^2+c^2+d^2=1) :
    2*(a*b+b*c+c*d) ≤ phi ∧
      ((phi*a=b ∧ b=c ∧ phi*d=c) → 2*(a*b+b*c+c*d)=phi) := by
  have id : phi*(phi-2*(a*b+b*c+c*d)) =
      (phi*a-b)^2+(phi*d-c)^2+phi*(b-c)^2 := by
    calc
      _ = phi^2*(a^2+b^2+c^2+d^2)-2*phi*(a*b+b*c+c*d) := by rw [norm]; ring
      _ = _ := by linarith [congrArg (fun e : ℝ => e*(b^2+c^2)) gold]
  constructor
  · apply sub_nonneg.mp
    apply nonneg_of_mul_nonneg_right _ pp
    rw [id]
    exact add_nonneg (add_nonneg (sq_nonneg _) (sq_nonneg _)) (mul_nonneg pp.le (sq_nonneg _))
  · rintro ⟨h1,h2,h3⟩
    have hz : phi*(phi-2*(a*b+b*c+c*d))=0 := by rw [id,h1,h3,h2];ring
    exact (sub_eq_zero.mp ((mul_eq_zero.mp hz).resolve_left pp.ne')).symm

-- M16. Eliminate the axial/nonaxial tidal cubic invariant.
theorem split (A B u v : ℝ) (order : u < v) (coefficient : 0 ≤ B)
    (nonaxial : A-B*u=0) (axial : 0 ≤ A-B*v) :
    B=0 ∧ A=0 := by
  have b : B=0 := by
    by_contra h
    linarith [mul_lt_mul_of_pos_left order (lt_of_le_of_ne coefficient (Ne.symm h))]
  rw [b] at nonaxial
  exact ⟨b, by linarith⟩

-- M17. Two local right-handed zeros and a nonvanishing left minor.
theorem divisor {K : Type} [Field K] (a b c d t u v left : K)
    (f1 : u≠0) (f2 : v≠0) (qqql : left ≠ 0) :
    let D := b*(c+t*a)-a*(d+t*b)
    (D*u=0 ↔ b*c=a*d) ∧ (D*v=0 ↔ b*c=a*d) ∧
    ¬ (D*u=0 ∧ D*v=0 ∧ left=0) := by
  dsimp
  rw [show b*(c+t*a)-a*(d+t*b)=b*c-a*d by ring]
  exact ⟨⟨fun h => sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right f1),
          fun e => by rw [e, sub_self, zero_mul]⟩,
         ⟨fun h => sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right f2),
          fun e => by rw [e, sub_self, zero_mul]⟩,fun h => qqql h.2.2⟩

#print axioms radiation
#print axioms reference
#print axioms split
#print axioms divisor
#print axioms generator
#print axioms extraSupport
#print axioms radar
#print axioms momentum
#print axioms magnetic
#print axioms inertia
#print axioms cone
#print axioms spin
#print axioms excess
#print axioms mirror
#print axioms sources
#print axioms marks
#print axioms heat
end Middle
