import Mathlib
set_option maxHeartbeats 2000000
namespace L397
-- Fourier basis, one orbital per translation character.
variable {n : ℕ}
theorem diagonal (z : Fin n → ℂ) (hz : Function.Injective z)
    (A : Fin n → Fin n → ℂ)
    (inv : ∀ i j, z i * A i j = A i j * z j)
    (i j : Fin n) (h : i ≠ j) : A i j = 0 := by
  have a : (z i - z j) * A i j = 0 := by
    rw [sub_mul, inv, mul_comm (A i j), sub_self]
  exact (mul_eq_zero.mp a).resolve_left (sub_ne_zero.mpr (fun e => h (hz e)))

-- Number-conserving Gaussian contraction in this basis, allowing two different
-- hoppings. The CAR Wick identity and vacuum projector are the physical hypotheses.
noncomputable def cov (C : Fin n → Fin n → ℂ) (a b : Fin n → ℂ) :=
  ∑ i, ∑ j, a i * b j * ((if j = i then C i i else 0) - C i j * C j i)

theorem allHoppings (z : Fin n → ℂ) (hz : Function.Injective z)
    (C : Fin n → Fin n → ℂ)
    (inv : ∀ i j, z i * C i j = C i j * z j)
    (pureC : ∀ i, ∑ j, C i j * C j i = C i i)
    (a b : Fin n → ℂ) : cov C a b = 0 := by
  unfold cov
  apply Finset.sum_eq_zero
  intro i _
  have p := pureC i
  rw [Finset.sum_eq_single i] at p
  · apply Finset.sum_eq_zero
    intro j _
    by_cases h : j = i
    · subst j
      simp [p]
    · simp [h, diagonal z hz C inv j i h]
  · intro j _ h
    simp [diagonal z hz C inv j i h]
  · simp

theorem evenInvisible (E O : ℝ → ℝ) (he : ∀ t, E (-t) = E t) (u : ℝ) :
    (O (-u) + E (-u)) - (O u + E u) = O (-u) - O u := by rw [he]; ring

-- Monic triangular basis t, t³, t³(t²-u²), t⁵(t²-u²), ...
def pivot (u x : ℝ) := x^3*(x^2-u^2)
def oddP (u a b c : ℝ) (q : Fin n → ℝ) (x : ℝ) :=
  a*x + b*x^3 + pivot u x * (c + ∑ i, q i*x^(2*i.val+2))

theorem slope (u a b c : ℝ) (q : Fin n → ℝ) :
    HasDerivAt (oddP u a b c q) a 0 := by
  have h : DifferentiableAt ℝ (fun x : ℝ => c + ∑ i, q i*x^(2*i.val+2)) 0 := by
    fun_prop
  have f := (((hasDerivAt_id' (0 : ℝ)).pow 3).mul
    (((hasDerivAt_id' (0 : ℝ)).pow 2).sub_const (u^2))).mul h.hasDerivAt
  have r := (((hasDerivAt_id' (0 : ℝ)).const_mul a).add
    (((hasDerivAt_id' (0 : ℝ)).pow 3).const_mul b)).add f
  unfold oddP pivot
  convert r using 1
  simp

theorem pivotPos (u : ℝ) (hu : 0 < u) (t : Fin n → ℝ)
    (lo : ∀ i, u ≤ t i) (top : ∃ i, u < t i) :
    0 < ∑ i, pivot u (t i) := by
  obtain ⟨j,hj⟩ := top
  apply Finset.sum_pos'
  · intro i _
    unfold pivot
    have a := lo i
    have b : 0 ≤ t i := by linarith
    exact mul_nonneg (by positivity) (by nlinarith)
  · refine ⟨j, Finset.mem_univ j, ?_⟩
    unfold pivot
    have b : 0 < t j := by linarith
    exact mul_pos (by positivity) (by nlinarith)

-- Each free tail has one and only one extension. This is an explicit
-- parametrization of the kernel in the above coordinates for all n.
theorem threePivots {m : ℕ} (u : ℝ) (hu : 0 < u) (t : Fin m → ℝ)
    (hp : 0 < ∑ i, pivot u (t i)) (q : Fin n → ℝ) :
    ∃! p : ℝ × ℝ × ℝ, p.1 = 0 ∧ oddP u p.1 p.2.1 p.2.2 q u = 0 ∧
        (∑ i, oddP u p.1 p.2.1 p.2.2 q (t i)) = 0 := by
  let A := ∑ i, pivot u (t i)
  let D := ∑ i, pivot u (t i) * (∑ j, q j*(t i)^(2*j.val+2))
  have hA : A ≠ 0 := ne_of_gt hp
  have eq (c : ℝ) : (∑ i, oddP u 0 0 c q (t i)) = A*c+D := by
    simp only [oddP, zero_mul, zero_add, mul_add, Finset.sum_add_distrib]
    unfold A D
    rw [Finset.sum_mul]
  refine ⟨(0,0,-D/A), ?_, ?_⟩
  · change (0 : ℝ) = 0 ∧ oddP u 0 0 (-D/A) q u = 0 ∧ (∑ i, oddP u 0 0 (-D/A) q (t i)) = 0
    refine ⟨rfl, by simp [oddP,pivot], ?_⟩
    rw [eq, mul_div_cancel₀ _ hA]
    ring
  · rintro ⟨a,b,c⟩ ⟨ha,hb,hc⟩
    change a = 0 at ha
    subst a
    change oddP u 0 b c q u = 0 at hb
    have b0 : b = 0 := by simpa [oddP,pivot,hu.ne'] using hb
    subst b
    change (∑ i, oddP u 0 0 c q (t i)) = 0 at hc
    rw [eq] at hc
    have c0 : c = -D/A := (eq_div_iff hA).mpr (by nlinarith)
    rw [c0]

theorem low (u a b : ℝ) (hu : 0 < u) (hs : a=0)
    (hv : a*u+b*u^3=0) : a=0 ∧ b=0 := by
  subst a
  simpa [hu.ne'] using hv

theorem count (r : ℕ) :
    (if (r+1)/2 < 3 then 0 else (r+1)/2 - 3) = max 0 ((r+1)/2 - 3) := by
  split <;> omega

theorem continuity (l r a b : ℝ) : (l-a)-(r-b)=(l-r)+(b-a) := by ring
theorem scale (x a b : ℝ) : (x+a)-(x+b)=a-b := by ring

#print axioms diagonal
#print axioms allHoppings
#print axioms evenInvisible
#print axioms slope
#print axioms pivotPos
#print axioms threePivots
#print axioms low
#print axioms count
#print axioms continuity
#print axioms scale

-- Rank in the odd coefficient coordinates. S is any submodule given by
-- the three homogeneous constraints. Projection to the tail is bijective.
theorem kernelRank {m : ℕ} (u : ℝ) (hu : 0 < u) (t : Fin m → ℝ)
    (hp : 0 < ∑ i, pivot u (t i))
    (S : Submodule ℝ ((ℝ × ℝ × ℝ) × (Fin n → ℝ)))
    (mem : ∀ p q, (p,q) ∈ S ↔ p.1 = 0 ∧ oddP u p.1 p.2.1 p.2.2 q u = 0 ∧
        (∑ i, oddP u p.1 p.2.1 p.2.2 q (t i)) = 0) :
    Module.finrank ℝ S = n := by
  let f : S →ₗ[ℝ] (Fin n → ℝ) :=
    { toFun := fun x => x.val.2
      map_add' := by intros; rfl
      map_smul' := by intros; rfl }
  have inj : Function.Injective f := by
    rintro ⟨⟨a,p⟩, ha⟩ ⟨⟨b,q⟩, hb⟩ he
    change p = q at he
    subst q
    have e : a = b := (threePivots u hu t hp p).unique ((mem a p).mp ha) ((mem b p).mp hb)
    subst b
    rfl
  have sur : Function.Surjective f := by
    intro q
    obtain ⟨p,he,_⟩ := threePivots u hu t hp q
    exact ⟨⟨(p,q),(mem p q).mpr he⟩,rfl⟩
  simpa using (LinearEquiv.ofBijective f ⟨inj,sur⟩).finrank_eq

#print axioms kernelRank
end L397
