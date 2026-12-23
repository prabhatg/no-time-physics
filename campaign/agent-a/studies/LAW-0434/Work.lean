import Mathlib
namespace L434

-- p is the signed projected displacement, q the squared norm of w, c = <w,b>.
def potential (R B p c q β : ℝ) (j : ℕ) :=
  2*R*(p - (j:ℝ)*β) + q - 2*c + B^2

theorem step (R a B p p' c c' q q' β : ℝ) (j : ℕ)
    (h : 2*R*(p' - β) + q' - 2*c' + B^2 ≤ 2*R*p + q)
    (hc : c ≤ (j:ℝ)*a*B) :
    potential R B p' c' q' β (j+1) ≤
    potential R B p c q β j + 2*(j:ℝ)*a*B - B^2 := by
  unfold potential
  push_cast
  linarith

theorem telescope (L : ℕ → ℝ) (a B : ℝ)
    (init : L 0 ≤ B^2)
    (h : ∀ j : ℕ, L (j+1) ≤ L j + 2*(j:ℝ)*a*B - B^2)
    (n : ℕ) :
    L n ≤ ((n:ℝ)-1)*((n:ℝ)*a*B-B^2) := by
  induction n with
  | zero => simpa using init
  | succ j ih =>
    push_cast
    linarith [h j]

theorem discardSquare (R p β q c B K : ℝ) (n : ℕ)
    (h : potential R B p c q β n ≤ K) (hs : 0 ≤ q - 2*c + B^2) :
    2*R*(p-(n:ℝ)*β) ≤ K := by
  unfold potential at h
  linarith

theorem pair (R a b x y n c d : ℝ)
    (hp : 2*R*(x - n*a) ≤ c) (hm : 2*R*(n*b-y) ≤ d) :
    R*(n*(b-a) - (y-x)) ≤ (c+d)/2 := by
  linarith

theorem radius (u v k : ℝ) (h : ∀ R : ℝ, 0 < R → R * (u-v) ≤ k) : u ≤ v := by
  by_contra! hn
  have hp : 0 < u-v := sub_pos.mpr hn
  have hh := h ((|k|+1)/(u-v)) (by positivity)
  rw [div_mul_cancel₀ _ hp.ne'] at hh
  linarith [le_abs_self k]

theorem rigid (d : ℝ) (hd : 0 ≤ d)
    (h : ∀ e : ℝ, 0 < e → ∃ n v : ℝ, 0 < n ∧ n*d ≤ v ∧ v < n*e) :
    d = 0 := by
  by_contra hne
  obtain ⟨n, v, _, hlo, hhi⟩ := h d (lt_of_le_of_ne hd (Ne.symm hne))
  exact (not_lt_of_ge hlo) hhi

theorem sandwich (a b c : ℝ) (hab : b ≤ a) (hbc : c ≤ b) (hca : a ≤ c) :
    a = b := by linarith

theorem path (A B C : Type) (f g : A → B) (r : B → C)
    (hr : Function.Injective r) (h : ∀ a, r (f a) = r (g a)) : f = g := by
  funext a
  exact hr (h a)

theorem orientation (t x y z : ℝ) (h : 0 ≤ t) (hl : 0 ≤ t^2-x^2-y^2-z^2) :
    x ≤ t := by nlinarith [sq_nonneg y,sq_nonneg z]

theorem tailShift (f : ℝ → ℝ) (k : ℝ) :
    (∃ b : ℝ, ∀ x, b ≤ f x) ↔ (∃ b : ℝ, ∀ x, b ≤ f x + k) := by
  constructor
  · rintro ⟨b, h⟩
    exact ⟨b+k, fun x => by linarith [h x]⟩
  · rintro ⟨b, h⟩
    exact ⟨b-k, fun x => by linarith [h x]⟩

theorem product (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (ua : a ≤ 1) (ub : b ≤ 1) (eq : a*b = 1) : a = 1 ∧ b = 1 := by
  constructor <;> nlinarith [mul_le_mul_of_nonneg_left ub ha, mul_le_mul_of_nonneg_left ua hb]

theorem equalLag (t v d s : ℝ) : t + d*v = (t - d*s) + d*(v+s) := by ring

theorem pairBudget (n k r D m : ℝ) (h : r*(n*k-m) ≤ (n-1)^2*D^2)
    (hp : 0 < r) : n*k - (n-1)^2*D^2/r ≤ m := by
  rw [sub_le_comm, le_div_iff₀ hp]
  linarith
end L434
#print axioms L434.step
#print axioms L434.telescope
#print axioms L434.discardSquare
#print axioms L434.pair
#print axioms L434.radius
#print axioms L434.rigid
#print axioms L434.sandwich
#print axioms L434.path
#print axioms L434.orientation
#print axioms L434.tailShift
#print axioms L434.product
#print axioms L434.equalLag
#print axioms L434.pairBudget
