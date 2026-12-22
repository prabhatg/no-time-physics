import Mathlib

open Module
open scoped BigOperators
namespace L406
noncomputable section

variable {n : ℕ}
abbrev V (n : ℕ) := Fin n → ℝ

def total (n : ℕ) : Dual ℝ (V n) where
  toFun x := ∑ i, x i
  map_add' x y := by simp [Finset.sum_add_distrib]
  map_smul' r x := by simp [Finset.mul_sum]

def liftRow (z : Fin n → ℤ) : V n := fun i => z i

def rows (A : Set (Fin n → ℤ)) : Submodule ℝ (V n) :=
  Submodule.span ℝ (liftRow '' A)

def closed (A : Set (Fin n → ℤ)) := ∀ z ∈ A, ∑ i, z i = 0

def conserved (A : Set (Fin n → ℤ)) (w : V n) :=
  ∀ z ∈ A, ∑ i, (z i : ℝ) * w i = 0

def cost (w : V n) : Dual ℝ (V n) where
  toFun x := ∑ i, x i * w i
  map_add' x y := by simp [add_mul, Finset.sum_add_distrib]
  map_smul' r x := by simp [Finset.mul_sum, mul_assoc]

theorem within {A : Set (Fin n → ℤ)} (h : closed A) :
    rows A ≤ LinearMap.ker (total n) := by
  apply Submodule.span_le.mpr
  rintro _ ⟨z,hz,rfl⟩
  change ∑ i, (z i : ℝ) = 0
  exact_mod_cast h z hz

theorem basisExpansion (f : Dual ℝ (V n)) (x : V n) :
    f x = ∑ i, x i * f (Pi.single i 1) := by
  have h : (∑ i, x i • (Pi.single i 1 : V n)) = x := by
    ext j
    simp [Finset.sum_apply, Pi.single_apply]
  calc
    _ = f (∑ i, x i • (Pi.single i 1 : V n)) := congrArg f h.symm
    _ = _ := by simp [map_sum]

theorem total_one (i : Fin n) : total n (Pi.single i 1) = 1 := by
  change ∑ j, (Pi.single i 1 : V n) j = 1
  simp [Pi.single_apply]

theorem dimension (i : Fin n) :
    finrank ℝ (LinearMap.ker (total n)) + 1 = n := by
  have ht : LinearMap.range (total n) = ⊤ := by
    apply LinearMap.range_eq_top.mpr
    intro t
    exact ⟨t • (Pi.single i 1 : V n), by rw [map_smul, total_one]; simp⟩
  have hd := LinearMap.finrank_range_add_finrank_ker (total n)
  rw [ht] at hd
  simpa [V, finrank_pi, add_comm] using hd

theorem criterion {A : Set (Fin n → ℤ)} (i : Fin n) (h : closed A) :
    (∀ w : V n, conserved A w → ∃ c : ℝ, ∀ j, w j = c) ↔
    rows A = LinearMap.ker (total n) := by
  constructor
  · intro only
    apply le_antisymm (within h)
    intro x hx
    rw [← Submodule.ker_mkQ (rows A), LinearMap.mem_ker]
    let B := Module.Free.chooseBasis ℝ (V n ⧸ rows A)
    apply B.repr.injective
    rw [map_zero]
    apply Finsupp.ext
    intro j
    let g := B.coord j
    let f := g.comp (rows A).mkQ
    let w : V n := fun j => f (Pi.single j 1)
    have hw : conserved A w := by
      intro z hz
      change (∑ j, liftRow z j * f (Pi.single j 1)) = 0
      rw [← basisExpansion]
      have hz' : liftRow z ∈ rows A :=
        Submodule.subset_span (Set.mem_image_of_mem liftRow hz)
      have hz0 : (rows A).mkQ (liftRow z) = 0 :=
        LinearMap.mem_ker.mp (by rw [Submodule.ker_mkQ]; exact hz')
      change g ((rows A).mkQ (liftRow z)) = 0
      rw [hz0, map_zero]
    obtain ⟨c,hc⟩ := only w hw
    have eq : f x = 0 := by
      rw [basisExpansion]
      change (∑ j, x j * w j) = 0
      simp_rw [hc]
      rw [← Finset.sum_mul]
      change total n x * c = 0
      rw [LinearMap.mem_ker.mp hx, zero_mul]
    exact eq
  · intro he w hw
    have hsub : rows A ≤ LinearMap.ker (cost w) := by
      apply Submodule.span_le.mpr
      rintro _ ⟨z,hz,rfl⟩
      exact hw z hz
    rw [he] at hsub
    refine ⟨w i, fun j => ?_⟩
    have mem : Pi.single j 1 - Pi.single i 1 ∈ LinearMap.ker (total n) := by
      rw [LinearMap.mem_ker, map_sub, total_one, total_one, sub_self]
    have hd := LinearMap.mem_ker.mp (hsub mem)
    rw [map_sub, sub_eq_zero] at hd
    simpa [cost, Pi.single_apply] using hd

theorem twoShort {A : Set (Fin n → ℤ)} (hn : 2 ≤ n) (h : closed A)
    (hr : finrank ℝ (rows A) ≤ n - 2) :
    ∃ w : V n, conserved A w ∧ ¬ ∃ c : ℝ, ∀ j, w j = c := by
  let i : Fin n := ⟨0, by omega⟩
  by_contra hnw
  have he := (criterion i h).mp (by
    intro w hw
    by_contra hn'
    exact hnw ⟨w, hw, hn'⟩)
  rw [he] at hr
  have hd := dimension i
  omega

theorem rankCriterion {A : Set (Fin n → ℤ)} (i : Fin n) (h : closed A) :
    (∀ w : V n, conserved A w → ∃ c : ℝ, ∀ j, w j = c) ↔
    finrank ℝ (rows A) = n - 1 := by
  rw [criterion i h]
  have hd := dimension i
  constructor
  · intro he
    rw [he]
    omega
  · intro hr
    apply Submodule.eq_of_le_of_finrank_eq (within h)
    omega

theorem smallGap (r d : ℤ) (hd : 0 < d) (h : 2 ≤ |r - d|) :
    |r+d| ≤ (d+1) * |r-d| := by
  have ht : |r+d| ≤ |r-d| + 2*d := by
    calc
      _ = |r-d + 2*d| := by ring_nf
      _ ≤ |r-d| + |2*d| := abs_add_le _ _
      _ = _ := by rw [abs_of_pos (show 0 < 2*d by omega)]
  nlinarith

theorem winding (r d C : ℤ) (hd : 0 < d) (h : 2 ≤ |r - d|)
    (ht : C * |r-d| < |r+d|) : C ≤ d := by
  have H := smallGap r d hd h
  by_contra hbad
  have hle : d + 1 ≤ C := by omega
  exact (not_le.mpr ht) (H.trans (mul_le_mul_of_nonneg_right hle (abs_nonneg _)))

theorem sharp (t : ℤ) (ht : 0 ≤ t) :
    |(6*t+7)+(6*t+5)| = ((6*t+5)+1) * |(6*t+7)-(6*t+5)| := by
  rw [abs_of_pos (show 0 < 6*t+7+(6*t+5) by omega),
      abs_of_pos (show 0 < 6*t+7-(6*t+5) by omega)]
  ring

-- Charges in W units, then divide by the measured magnitude of electron charge.
def up (r d : ℝ) := (3*d+r)/(6*d)
def down (r d : ℝ) := (r-3*d)/(6*d)
def electron (r d : ℝ) := -(r+d)/(2*d)
def ratio (r d : ℝ) := |(up r d + 2 * down r d) / electron r d|

theorem chargeRatio (r d : ℝ) (hd : 0 < d) :
    ratio r d = |r-d| / |r+d| := by
  have hn : up r d + 2 * down r d = (r-d)/(2*d) := by
    unfold up down
    field_simp
    <;> ring
  unfold ratio electron
  have he : ((r-d)/(2*d)) / (-(r+d)/(2*d)) = (r-d)/(-(r+d)) := by
    by_cases h : r+d = 0
    · simp [h]
    · field_simp
  rw [hn, he, abs_div, abs_neg]

theorem latticeBound (r d : ℤ) (hd : 0 < d) (hr : r % 6 = 1) (ho : d % 2 = 1)
    (hn : r ≠ d) (he : r+d ≠ 0) :
    1 / ((d : ℝ)+1) ≤ ratio r d := by
  have hd' : (0 : ℝ) < d := by exact_mod_cast hd
  have he' : (r : ℝ) + d ≠ 0 := by exact_mod_cast he
  have hgap : 2 ≤ |r-d| := by
    rcases le_total 0 (r-d) with h | h
    · rw [abs_of_nonneg h]; omega
    · rw [abs_of_nonpos h]; omega
  have h := smallGap r d hd hgap
  rw [chargeRatio _ _ hd', div_le_div_iff₀ (by positivity) (abs_pos.mpr he'), one_mul, mul_comm]
  exact_mod_cast h

theorem firstMinimum (r : ℤ) (hr : r % 6 = 1) (hn : r ≠ 1) :
    (3 : ℝ)/4 ≤ ratio r 1 := by
  have hb : 3 * |r+1| ≤ 4 * |r-1| := by
    rcases le_total 0 (r+1) with h | h
    · rw [abs_of_nonneg h, abs_of_nonneg (show 0 ≤ r-1 by omega)]
      omega
    · rw [abs_of_nonpos h, abs_of_nonpos (show r-1 ≤ 0 by omega)]
      omega
  have hz : r + 1 ≠ 0 := by omega
  have he : (r : ℝ) + 1 ≠ 0 := by exact_mod_cast hz
  rw [chargeRatio _ _ (by norm_num), div_le_div_iff₀ (by norm_num) (abs_pos.mpr he),
    mul_comm _ (4 : ℝ)]
  exact_mod_cast hb

theorem firstAttained : ratio 7 1 = 3 / 4 := by
  rw [chargeRatio _ _ (by norm_num)]
  norm_num

theorem broken (r d : ℤ) (h : 4 * (3*r - 3*d) = 0) : r = d := by omega

theorem matched (p q : ℝ) (h : p = q) (hp : 0 < q) : p / q = 1 :=
  (div_eq_one_iff_eq hp.ne').mpr h

end
end L406
#print axioms L406.within
#print axioms L406.basisExpansion
#print axioms L406.total_one
#print axioms L406.dimension
#print axioms L406.criterion
#print axioms L406.twoShort
#print axioms L406.rankCriterion
#print axioms L406.smallGap
#print axioms L406.winding
#print axioms L406.sharp
#print axioms L406.chargeRatio
#print axioms L406.latticeBound
#print axioms L406.firstMinimum
#print axioms L406.firstAttained
#print axioms L406.broken
#print axioms L406.matched
