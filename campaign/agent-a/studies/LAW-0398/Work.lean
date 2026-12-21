import Mathlib
set_option maxHeartbeats 2000000
namespace L398
open Finset

-- Componentwise over any real operator basis. Indices are shifted forward.
noncomputable def D (f : ℕ → ℝ) (i : ℕ) := f (i+1)-f i
noncomputable def W (n : ℕ) (f g : ℕ → ℝ) := ∑ i ∈ range n, f i*g i
noncomputable def shift (f : ℕ → ℝ) (k i : ℕ) := f (i+k)

theorem parts (n : ℕ) (w a : ℕ → ℝ) :
    W n w (D a) = w n*a n - w 0*a 0 - W n (D w) (shift a 1) := by
  unfold W
  rw [eq_sub_iff_add_eq, ← sum_add_distrib]
  calc
    _ = ∑ i ∈ range n, (w (i+1)*a (i+1)-w i*a i) := by
      apply sum_congr rfl
      intro i _
      unfold D shift
      ring
    _ = _ := sum_range_sub (fun i => w i*a i) n

noncomputable def ends (n : ℕ) (w b : ℕ → ℝ) :=
  w n*D b n - w 0*D b 0 - (D w n*b (n+1)-D w 0*b 1)

theorem twice (n : ℕ) (w b : ℕ → ℝ) :
    W n w (D (D b)) = ends n w b + W n (D (D w)) (shift b 2) := by
  rw [parts]
  have e : shift (D b) 1 = D (shift b 1) := by funext i; rfl
  rw [e, parts]
  unfold ends shift
  ring

theorem linearEnds (n : ℕ) (w b : ℕ → ℝ) (s : ℝ) (lin : ∀ i, D w i = s) :
    W n w (D (D b)) = ends n w b := by
  rw [twice]
  have h : ∀ i, D (D w) i = 0 := fun i => by
    change D w (i+1) - D w i = 0
    rw [lin,lin,sub_self]
  simp [W,h]

theorem curvedBulk (n : ℕ) (w b : ℕ → ℝ) (κ : ℝ) (hk : κ ≠ 0)
    (curv : ∀ i, D (D w) i = κ)
    (detected : (∑ i ∈ range n, b (i+2)) ≠ 0) :
    W n w (D (D b)) ≠ ends n w b := by
  rw [twice]
  have h : W n (D (D w)) (shift b 2) = κ * ∑ i ∈ range n, b (i+2) := by
    simp [W,shift,curv,Finset.mul_sum]
  rw [h]
  exact fun e => mul_ne_zero hk detected (add_left_cancel (e.trans (add_zero _).symm))

-- Probe dual to one interior translate, with no cancellation.
theorem dualProbe (n k : ℕ) (w b : ℕ → ℝ) (hk : k < n)
    (curv : D (D w) k ≠ 0) (atK : b (k+2) ≠ 0)
    (off : ∀ i, i ≠ k → b (i+2)=0) :
    W n w (D (D b)) ≠ ends n w b := by
  rw [twice]
  have h : W n (D (D w)) (shift b 2) = D (D w) k * b (k+2) := by
    unfold W shift
    rw [sum_eq_single k]
    · intro i _ hi
      rw [off i hi,mul_zero]
    · simp [hk]
  rw [h]
  exact fun e => mul_ne_zero curv atK (add_left_cancel (e.trans (add_zero _).symm))

-- One derivative with an interior impulse: a linear weight detects it.
theorem linearCounter :
    W 3 (fun i => i) (D (fun i => if i=1 then 1 else 0)) = -1 := by
  norm_num [W,D,Finset.sum_range_succ]

-- The constant negative second difference of the parabola annihilates
-- any interior pattern whose sum vanishes, including a third difference.
theorem zeroMean (n : ℕ) (w b : ℕ → ℝ) (κ : ℝ)
    (curv : ∀ i, D (D w) i = κ) (hz : (∑ i ∈ range n, b (i+2)) = 0) :
    W n w (D (D b)) = ends n w b := by
  rw [twice]
  have h : W n (D (D w)) (shift b 2) = κ * ∑ i ∈ range n, b (i+2) := by
    simp [W,shift,curv,Finset.mul_sum]
  rw [h,hz,mul_zero,add_zero]

theorem scalarBall (d x : ℝ) (hd : d ≠ 0)
    (stat : (d-1)/2 = 2*d*x) : x = (d-1)/(4*d) := by
  apply (eq_div_iff (mul_ne_zero (by norm_num) hd : 4*d ≠ 0)).mpr
  nlinarith

theorem dictionary (r x y : ℝ) : r*x + r*(y-x) = r*y := by ring
theorem species : (4*(1-6*((1:ℝ)/6))+45-4*12) = -3 := by norm_num
#print axioms parts
#print axioms twice
#print axioms linearEnds
#print axioms curvedBulk
#print axioms dualProbe
#print axioms linearCounter
#print axioms zeroMean
#print axioms scalarBall
#print axioms dictionary
#print axioms species
end L398
