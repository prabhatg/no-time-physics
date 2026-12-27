import Mathlib
namespace L488

-- A word of interaction events. true is A, false is B, as in L487.
def numA : List Bool → ℕ
 | [] => 0
 | true :: xs => numA xs + 1
 | false :: xs => numA xs
def numB : List Bool → ℕ
 | [] => 0
 | true :: xs => numB xs
 | false :: xs => numB xs + 1
-- B-before-A pairs in list order (L487.inversions) and A-before-B pairs.
def inversions : List Bool → ℕ
 | [] => 0
 | true :: xs => inversions xs
 | false :: xs => inversions xs + numA xs
def coinv : List Bool → ℕ
 | [] => 0
 | true :: xs => coinv xs + numB xs
 | false :: xs => coinv xs
def op {M : Type} [Monoid M] (A B : M) : List Bool → M
 | [] => 1
 | true :: xs => A * op A B xs
 | false :: xs => B * op A B xs

-- The controller of LAW-0487 and of Agent B's check.py. In op the head of the
-- list is the leftmost factor, so it acts last. ctrl reads the tail first.
def ctrl : List Bool → ℕ × ℕ × ℕ
 | [] => (0, 0, 0)
 | true :: xs => (((ctrl xs).1 + 1) % 2, (ctrl xs).2.1, ((ctrl xs).2.2 + (ctrl xs).2.1) % 2)
 | false :: xs => ((ctrl xs).1, ((ctrl xs).2.1 + 1) % 2, (ctrl xs).2.2)

theorem ctrlCounts (xs : List Bool) :
    ctrl xs = (numA xs % 2, numB xs % 2, coinv xs % 2) := by
  induction xs with
  | nil => rfl
  | cons b xs ih =>
    cases b
    · simp only [ctrl, numA, numB, coinv, ih]
      refine Prod.ext rfl (Prod.ext ?_ rfl)
      show (numB xs % 2 + 1) % 2 = (numB xs + 1) % 2
      omega
    · simp only [ctrl, numA, numB, coinv, ih]
      refine Prod.ext ?_ (Prod.ext rfl ?_)
      · show (numA xs % 2 + 1) % 2 = (numA xs + 1) % 2
        omega
      · show (coinv xs % 2 + numB xs % 2) % 2 = (coinv xs + numB xs) % 2
        omega

theorem pairCount (xs : List Bool) :
    inversions xs + coinv xs = numA xs * numB xs := by
  induction xs with
  | nil => rfl
  | cons b xs ih =>
    cases b
    · simp only [inversions, coinv, numA, numB, Nat.mul_succ]
      omega
    · simp only [inversions, coinv, numA, numB, Nat.succ_mul]
      omega

-- Acceptance at 001 gives exactly the hypotheses of L487.oddWord.
theorem acceptOdd (xs : List Bool) (h : ctrl xs = (0, 0, 1)) :
    ∃ m n k, numA xs = 2*m ∧ numB xs = 2*n ∧ inversions xs = 2*k+1 := by
  rw [ctrlCounts] at h
  have ha : numA xs % 2 = 0 := congrArg Prod.fst h
  have hb : numB xs % 2 = 0 := congrArg (fun p => p.2.1) h
  have hc : coinv xs % 2 = 1 := congrArg (fun p => p.2.2) h
  have hp := pairCount xs
  have e : numA xs * numB xs = 2 * ((numA xs / 2) * numB xs) := by
    have : numA xs = 2 * (numA xs / 2) := by omega
    conv => lhs; rw [this]
    rw [Nat.mul_assoc]
  refine ⟨numA xs / 2, numB xs / 2, inversions xs / 2, by omega, by omega, ?_⟩
  omega

theorem idleEven (xs : List Bool) (h : ctrl xs = (0, 0, 0)) :
    ∃ m n k, numA xs = 2*m ∧ numB xs = 2*n ∧ inversions xs = 2*k := by
  rw [ctrlCounts] at h
  have ha : numA xs % 2 = 0 := congrArg Prod.fst h
  have hb : numB xs % 2 = 0 := congrArg (fun p => p.2.1) h
  have hc : coinv xs % 2 = 0 := congrArg (fun p => p.2.2) h
  have hp := pairCount xs
  have e : numA xs * numB xs = 2 * ((numA xs / 2) * numB xs) := by
    have : numA xs = 2 * (numA xs / 2) := by omega
    conv => lhs; rw [this]
    rw [Nat.mul_assoc]
  refine ⟨numA xs / 2, numB xs / 2, inversions xs / 2, by omega, by omega, ?_⟩
  omega

section
variable {M : Type} [Monoid M] (A B s : M)

-- move and order restate L487.move and L487.order so that this file stands alone.
theorem move (h : B*A = s*(A*B)) (ha : A*s = s*A) (n : ℕ) :
    B*A^n = s^n * (A^n * B) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ', pow_succ' s, ← mul_assoc, h, mul_assoc, mul_assoc A, ih]
    have c : A * s^n = s^n * A := (show Commute A s from ha).pow_right n
    simp only [mul_assoc]
    rw [← mul_assoc A, c]
    simp only [mul_assoc]

theorem order (h : B*A = s*(A*B)) (ha : A*s = s*A) (hb : B*s = s*B)
    (xs : List Bool) :
    op A B xs = s^(inversions xs) * (A^(numA xs) * B^(numB xs)) := by
  induction xs with
  | nil => simp [op, inversions, numA, numB]
  | cons b xs ih =>
    cases b
    · have c : B * s^(inversions xs) = s^(inversions xs) * B :=
        (show Commute B s from hb).pow_right _
      simp only [op, inversions, numA, numB, ih, pow_add, pow_one]
      rw [← mul_assoc, c, mul_assoc, ← mul_assoc B, move A B s h ha]
      simp only [mul_assoc, (show Commute B (B ^ numB xs) from
        (Commute.refl B).pow_right _).eq]
    · have c : A * s^(inversions xs) = s^(inversions xs) * A :=
        (show Commute A s from ha).pow_right _
      simp only [op, inversions, numA, numB, ih, pow_succ']
      rw [← mul_assoc, c]
      simp only [mul_assoc]

-- The controller alone decides the gate. No count or parity is assumed.
theorem acceptGate (h : B*A = s*(A*B)) (ha : A*s = s*A) (hb : B*s = s*B)
    (aa : A^2 = 1) (bb : B^2 = 1) (ss : s^2 = 1) (xs : List Bool)
    (hc : ctrl xs = (0, 0, 1)) : op A B xs = s := by
  obtain ⟨m, n, k, u, v, i⟩ := acceptOdd xs hc
  rw [order A B s h ha hb, u, v, i, pow_mul A, pow_mul B, aa, bb, pow_succ,
    pow_mul s, ss]
  simp

theorem idleGate (h : B*A = s*(A*B)) (ha : A*s = s*A) (hb : B*s = s*B)
    (aa : A^2 = 1) (bb : B^2 = 1) (ss : s^2 = 1) (xs : List Bool)
    (hc : ctrl xs = (0, 0, 0)) : op A B xs = 1 := by
  obtain ⟨m, n, k, u, v, i⟩ := idleEven xs hc
  rw [order A B s h ha hb, u, v, i, pow_mul A, pow_mul B, aa, bb, pow_mul s, ss]
  simp

-- If the effect commutes with the sign, odd and even closures give equal readings
-- under any cyclic functional.
theorem noGap {K : Type} (τ : M → K) (cyc : ∀ x y, τ (x*y) = τ (y*x))
    (E S ρ : M) (hS : S*S = 1) (hc : E*S = S*E) :
    τ (E*(S*ρ*S)) = τ (E*ρ) := by
  calc τ (E*(S*ρ*S)) = τ (S*(E*ρ*S)) := by
        congr 1
        rw [← mul_assoc, ← mul_assoc, hc, mul_assoc S E ρ, mul_assoc S (E*ρ) S]
    _ = τ ((E*ρ*S)*S) := cyc _ _
    _ = τ (E*ρ) := by rw [mul_assoc, hS, mul_one]
end

-- A record updated by one map per event.
def rep {R : Type} (f : R → R) : ℕ → R → R
 | 0, r => r
 | n+1, r => f (rep f n r)
def record {R : Type} (TA TB : R → R) : List Bool → R → R
 | [], r => r
 | true :: xs, r => TA (record TA TB xs r)
 | false :: xs, r => TB (record TA TB xs r)

theorem pastRep {R : Type} (TA TB : R → R) (h : ∀ r, TB (TA r) = TA (TB r))
    (n : ℕ) (r : R) : TB (rep TA n r) = rep TA n (TB r) := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [rep]; rw [h, ih]

-- Commuting updates see the two counts and nothing else.
theorem countsOnly {R : Type} (TA TB : R → R) (h : ∀ r, TB (TA r) = TA (TB r))
    (xs : List Bool) (r : R) :
    record TA TB xs r = rep TA (numA xs) (rep TB (numB xs) r) := by
  induction xs with
  | nil => rfl
  | cons b xs ih =>
    cases b
    · simp only [record, numA, numB, ih, rep]
      exact pastRep TA TB h _ _
    · simp only [record, numA, numB, ih, rep]

theorem orderBlind {R : Type} (TA TB : R → R) (h : ∀ r, TB (TA r) = TA (TB r))
    (xs ys : List Bool) (a : numA xs = numA ys) (b : numB xs = numB ys) (r : R) :
    record TA TB xs r = record TA TB ys r := by
  rw [countsOnly TA TB h, countsOnly TA TB h, a, b]

-- ABAB and AABB have equal counts and opposite order parity.
theorem matchedWords :
    numA [true,false,true,false] = numA [true,true,false,false] ∧
    numB [true,false,true,false] = numB [true,true,false,false] ∧
    ctrl [true,false,true,false] = (0,0,1) ∧
    ctrl [true,true,false,false] = (0,0,0) := by decide

-- Quanta from an emitter on one edge of the controller square: one per A event
-- that happens while the B parity is odd.
def edgeA : List Bool → ℕ
 | [] => 0
 | true :: xs => edgeA xs + numB xs % 2
 | false :: xs => edgeA xs

-- The emitted number has the parity of the order bit. It never exceeds the A count.
theorem edgeParity (xs : List Bool) : edgeA xs % 2 = coinv xs % 2 := by
  induction xs with
  | nil => rfl
  | cons b xs ih =>
    cases b
    · simpa only [edgeA, coinv] using ih
    · simp only [edgeA, coinv]
      omega

theorem edgeAtMost (xs : List Bool) : edgeA xs ≤ numA xs := by
  induction xs with
  | nil => exact Nat.le_refl 0
  | cons b xs ih =>
    cases b
    · simpa only [edgeA, numA] using ih
    · simp only [edgeA, numA]
      omega

theorem edgeMark (xs : List Bool) : (ctrl xs).2.2 = edgeA xs % 2 := by
  rw [ctrlCounts, edgeParity]

-- Any additive quantity moved per event is fixed by the two counts.
def charge {Q : Type} [AddCommMonoid Q] (u v : Q) : List Bool → Q
 | [] => 0
 | true :: xs => u + charge u v xs
 | false :: xs => v + charge u v xs

theorem chargeCounts {Q : Type} [AddCommMonoid Q] (u v : Q) (xs : List Bool) :
    charge u v xs = numA xs • u + numB xs • v := by
  induction xs with
  | nil => simp [charge, numA, numB]
  | cons b xs ih =>
    cases b
    · simp only [charge, numA, numB, ih, succ_nsmul]
      abel
    · simp only [charge, numA, numB, ih, succ_nsmul]
      abel

-- Two branches. a and b are the diagonal of an effect, x its real off-diagonal.
theorem effectCorner (a b x : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (ha1 : a ≤ 1) (hb1 : b ≤ 1)
    (h1 : x^2 ≤ a*b) (h2 : x^2 ≤ (1-a)*(1-b)) : 4*x^2 ≤ 1 := by
  rcases le_total (a+b) 1 with h | h
  · have e : 0 ≤ (1 - (a+b)) * (1 + (a+b)) :=
      mul_nonneg (by linarith) (by linarith)
    nlinarith [sq_nonneg (a-b)]
  · have e : 0 ≤ ((a+b) - 1) * (3 - (a+b)) :=
      mul_nonneg (by linarith) (by linarith)
    nlinarith [sq_nonneg (a-b)]

theorem emissionGap (cp cm a b x : ℝ) :
    (cp^2*a + cm^2*b + 2*cp*cm*x) - (cp^2*a + cm^2*b - 2*cp*cm*x) = 4*cp*cm*x := by
  ring

theorem emissionCeiling (cp cm x : ℝ) (hx : 4*x^2 ≤ 1) :
    (4*cp*cm*x)^2 ≤ (2*cp*cm)^2 := by
  have e : (4*cp*cm*x)^2 = (2*cp*cm)^2 * (4*x^2) := by ring
  have k := mul_le_mul_of_nonneg_left hx (sq_nonneg (2*cp*cm))
  rw [e]
  linarith

theorem ceilingAtMostOne (cp cm : ℝ) (h : cp^2 + cm^2 = 1) : (2*cp*cm)^2 ≤ 1 := by
  have e : (2*cp*cm)^2 = (cp^2+cm^2)^2 - (cp^2-cm^2)^2 := by ring
  rw [e, h]
  nlinarith [sq_nonneg (cp^2 - cm^2)]

theorem plusPlus (cp cm : ℝ) (hp : cp^2 = 3/4) (hm : cm^2 = 1/4) :
    (2*cp*cm)^2 = 3/4 := by
  have e : (2*cp*cm)^2 = 4 * cp^2 * cm^2 := by ring
  rw [e, hp, hm]
  norm_num

-- A boost v and a translation a, there and back. w stands for v/c^2.
theorem boostLoopTime (t x a v w g : ℝ) (h : g^2*(1 - v*w) = 1) :
    g*(g*(t - w*(x+a)) + w*(g*((x+a) - v*t) - a)) = t - g*w*a := by
  linear_combination t * h

theorem boostLoopSpace (t x a v w g : ℝ) (h : g^2*(1 - v*w) = 1) :
    g*((g*((x+a) - v*t) - a) + v*(g*(t - w*(x+a)))) = x - (g - 1)*a := by
  linear_combination (x + a) * h

theorem galileiLoop (t x a v : ℝ) : ((x + a) - v*t - a) + v*t = x := by ring

theorem massPhase (m v x a : ℝ) : m*v*(x + a) - m*v*x = m*v*a := by ring

-- One-qubit record over any field holding h with 2 h^2 = 1. A is Z, B is the Hadamard reflection.
def regA {K : Type} [Field K] : K × K → K × K
 | (u, d) => (u, -d)
def regB {K : Type} [Field K] (h : K) : K × K → K × K
 | (u, d) => (h*(u+d), h*(u-d))
def reg {K : Type} [Field K] (h : K) : List Bool → K × K
 | [] => (1, 0)
 | true :: xs => regA (reg h xs)
 | false :: xs => regB h (reg h xs)
def ray {K : Type} [Field K] (h : K) (b m : ℕ) : K × K :=
  if b = 0 then (if m = 0 then (1, 0) else (0, 1)) else (if m = 0 then (h, h) else (h, -h))

theorem registerRay {K : Type} [Field K] (h : K) (hh : 2*h^2 = 1) (xs : List Bool) :
    ∃ ε : K, (ε = 1 ∨ ε = -1) ∧
      reg h xs = (ε * (ray h (numB xs % 2) (coinv xs % 2)).1,
                  ε * (ray h (numB xs % 2) (coinv xs % 2)).2) := by
  induction xs with
  | nil => exact ⟨1, Or.inl rfl, by simp [reg, ray, numB, coinv]⟩
  | cons e xs ih =>
    obtain ⟨ε, hε, eq⟩ := ih
    rcases Nat.mod_two_eq_zero_or_one (numB xs) with hb | hb <;>
    rcases Nat.mod_two_eq_zero_or_one (coinv xs) with hm | hm <;>
    cases e
    all_goals
      first
      | (have hb' : (numB xs + 1) % 2 = 1 := by omega)
      | (have hb' : (numB xs + 1) % 2 = 0 := by omega)
    all_goals
      first
      | (have hm' : (coinv xs + numB xs) % 2 = 0 := by omega)
      | (have hm' : (coinv xs + numB xs) % 2 = 1 := by omega)
    all_goals
      simp only [reg, numB, coinv, eq, hb, hm, hb', hm', ray, regA, regB, if_true, if_false,
        one_ne_zero, Nat.one_ne_zero, reduceIte]
    all_goals
      first
      | (refine ⟨ε, hε, ?_⟩
         rw [Prod.mk.injEq]
         constructor <;> first | ring1 | linear_combination ε * hh)
      | (refine ⟨-ε, ?_, ?_⟩
         · rcases hε with r | r <;> simp [r]
         · rw [Prod.mk.injEq]
           constructor <;> ring1)

-- At odd closure the record reads one. At even closure it reads zero. Every word.
theorem registerAccept {K : Type} [Field K] (h : K) (hh : 2*h^2 = 1) (xs : List Bool)
    (hc : ctrl xs = (0, 0, 1)) :
    (reg h xs).1 = 0 ∧ ((reg h xs).2 = 1 ∨ (reg h xs).2 = -1) := by
  rw [ctrlCounts] at hc
  have hb : numB xs % 2 = 0 := congrArg (fun p => p.2.1) hc
  have hm : coinv xs % 2 = 1 := congrArg (fun p => p.2.2) hc
  obtain ⟨ε, hε, eq⟩ := registerRay h hh xs
  rw [eq, hb, hm]
  simp only [ray, if_true, one_ne_zero, if_false, mul_zero, mul_one, reduceIte]
  exact ⟨trivial, hε⟩

theorem registerIdle {K : Type} [Field K] (h : K) (hh : 2*h^2 = 1) (xs : List Bool)
    (hc : ctrl xs = (0, 0, 0)) :
    ((reg h xs).1 = 1 ∨ (reg h xs).1 = -1) ∧ (reg h xs).2 = 0 := by
  rw [ctrlCounts] at hc
  have hb : numB xs % 2 = 0 := congrArg (fun p => p.2.1) hc
  have hm : coinv xs % 2 = 0 := congrArg (fun p => p.2.2) hc
  obtain ⟨ε, hε, eq⟩ := registerRay h hh xs
  rw [eq, hb, hm]
  simp only [ray, if_true, mul_zero, mul_one, reduceIte]
  exact ⟨hε, trivial⟩

theorem registerOdd {K : Type} [Field K] (h : K) (hh : 2*h^2 = 1) :
    regB h (regA (regB h (regA (1, 0)))) = (0, 1) := by
  simp only [regA, regB, Prod.mk.injEq]
  constructor
  · ring
  · linear_combination hh

theorem registerEven {K : Type} [Field K] (h : K) (hh : 2*h^2 = 1) :
    regB h (regB h (regA (regA (1, 0)))) = (1, 0) := by
  simp only [regA, regB, Prod.mk.injEq]
  constructor
  · linear_combination hh
  · ring
end L488
#print axioms L488.ctrlCounts
#print axioms L488.pairCount
#print axioms L488.acceptOdd
#print axioms L488.idleEven
#print axioms L488.move
#print axioms L488.order
#print axioms L488.acceptGate
#print axioms L488.idleGate
#print axioms L488.noGap
#print axioms L488.pastRep
#print axioms L488.countsOnly
#print axioms L488.orderBlind
#print axioms L488.matchedWords
#print axioms L488.edgeParity
#print axioms L488.edgeAtMost
#print axioms L488.edgeMark
#print axioms L488.chargeCounts
#print axioms L488.effectCorner
#print axioms L488.emissionGap
#print axioms L488.emissionCeiling
#print axioms L488.ceilingAtMostOne
#print axioms L488.plusPlus
#print axioms L488.boostLoopTime
#print axioms L488.boostLoopSpace
#print axioms L488.galileiLoop
#print axioms L488.massPhase
#print axioms L488.registerRay
#print axioms L488.registerAccept
#print axioms L488.registerIdle
#print axioms L488.registerOdd
#print axioms L488.registerEven
