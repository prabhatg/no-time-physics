import Ports
open Finset Filter
namespace L350
noncomputable section

def slope (n : ℕ) : ℝ :=
  ((n:ℝ)+2)*(n+3)/(((n:ℝ)+5)*(n+6))

theorem rising : StrictMono slope := by
  apply strictMono_nat_of_lt_succ
  intro n
  unfold slope
  push_cast
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  ring_nf
  linarith [Nat.cast_nonneg (α := ℝ) n, sq_nonneg (n:ℝ)]

theorem running (a b : ℕ → ℝ) (bp : ∀ i, 0 < b i)
    (a0 : a 0 / b 0 < slope 0)
    (ds : ∀ i, b i < b (i+1))
    (da : ∀ i, a (i+1) - a i = slope i * (b (i+1) - b i)) :
    StrictMono (fun i => a i / b i) := by
  have up : ∀ i, a i / b i < slope i := by
    intro i
    induction i with
    | zero => exact a0
    | succ n ih =>
      apply lt_trans _ (rising (Nat.lt_succ_self n))
      rw [div_lt_iff₀ (bp _)]
      linarith [da n, (div_lt_iff₀ (bp n)).mp ih]
  apply strictMono_nat_of_lt_succ
  intro i
  change a i / b i < a (i+1) / b (i+1)
  rw [div_lt_div_iff₀ (bp i) (bp _)]
  have h := mul_pos (sub_pos.mpr ((div_lt_iff₀ (bp i)).mp (up i))) (sub_pos.mpr (ds i))
  nlinarith [congrArg (fun v : ℝ => v * b i) (da i)]

def part (a : ℕ → ℝ) (x : ℝ) (n : ℕ) : ℝ := ∑ i ∈ range n, a i * x^i

def gap (a b : ℕ → ℝ) (x y : ℝ) (n : ℕ) :=
  part a y n * part b x n - part a x n * part b y n

theorem expansion (a b : ℕ → ℝ) (x y : ℝ) (n : ℕ) :
    gap a b x y (n+1) - gap a b x y n =
      ∑ i ∈ range n, (a n*b i - a i*b n)*(y^n*x^i - x^n*y^i) := by
  simp only [gap, part, sum_range_succ]
  let h := fun i => a n*y^n*(b i*x^i) + b n*x^n*(a i*y^i)
                     - a n*x^n*(b i*y^i) - b n*y^n*(a i*x^i)
  trans ∑ i ∈ range n, h i
  · simp only [h, sum_sub_distrib, sum_add_distrib, ← mul_sum]
    ring
  · apply sum_congr rfl
    intro i _
    unfold h
    ring

theorem orderedPower (x y : ℝ) (hx : 0 ≤ x) (hxy : x < y)
    (i n : ℕ) (hi : i < n) : 0 ≤ y^n*x^i-x^n*y^i := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hi.le
  have hy : 0 ≤ y := hx.trans hxy.le
  rw [pow_add, pow_add]
  have t := mul_nonneg (mul_nonneg (pow_nonneg hx i) (pow_nonneg hy i))
    (sub_nonneg.mpr (pow_le_pow_left₀ hx hxy.le k))
  linarith

theorem series (a b : ℕ → ℝ) (bp : ∀ i, 0 < b i)
    (hr : StrictMono (fun i => a i / b i))
    (x y : ℝ) (hx : 0 ≤ x) (hxy : x < y)
    (ax ay bx byy : ℝ) (px : 0 < bx) (pyy : 0 < byy)
    (hax : Tendsto (part a x) atTop (nhds ax))
    (hay : Tendsto (part a y) atTop (nhds ay))
    (hbx : Tendsto (part b x) atTop (nhds bx))
    (hby : Tendsto (part b y) atTop (nhds byy)) :
    ax / bx < ay / byy := by
  have minor : ∀ i n : ℕ, i < n → 0 < a n*b i - a i*b n := by
    intro i n h
    exact sub_pos.mpr ((div_lt_div_iff₀ (bp i) (bp n)).mp (hr h))
  have m : Monotone (gap a b x y) := by
    apply monotone_nat_of_le_succ
    intro n
    rw [← sub_nonneg, expansion]
    apply sum_nonneg
    intro i hi
    exact mul_nonneg (minor i n (mem_range.mp hi)).le (orderedPower x y hx hxy i n (mem_range.mp hi))
  have first : 0 < gap a b x y 2 := by
    have e := expansion a b x y 1
    have z : gap a b x y 1 = 0 := by simp [gap, part]
    rw [z] at e
    simp only [sub_zero, sum_range_one, pow_zero, pow_one, mul_one] at e
    rw [e]
    exact mul_pos (minor 0 1 (by decide)) (sub_pos.mpr hxy)
  have tt : Tendsto (gap a b x y) atTop (nhds (ay*bx-ax*byy)) :=
    (hay.mul hbx).sub (hax.mul hby)
  rw [div_lt_div_iff₀ px pyy, ← sub_pos]
  exact lt_of_lt_of_le first (ge_of_tendsto tt (eventually_atTop.2 ⟨2,fun _ hn => m hn⟩))

theorem normCancel (a b w : ℝ) (hb : 0 < b) (hw : 0 < w) :
    (w*a)/(w*b)=a/b := by
  field_simp
  ring

theorem scale (k x v : ℝ)  : (k*x)^2*v = k^2*(x^2*v) := by ring

theorem disjoint (r s a b c d : ℝ)
    (X : 5*r ≤ 4*s → 100*b < 97*a)
    (Y : 4*s ≤ 5*r → 103*c < 100*d) (ha : 0 < a) (hc : 0 < c) :
    b ≠ a ∨ d ≠ c := by
  rcases le_total (5*r) (4*s) with h|h
  · left; linarith [X h]
  · right; linarith [Y h]

theorem lagRadius (l : ℝ) : 3*(8*l/3)/8 = l := by ring
theorem staticClosure (R r H : ℝ) (h : H^2*(R^2+r^2)=1) :
    H^2*(R^2+3*(8*r^2/3)/8)=1 := by rw [lagRadius, h]

theorem gram3 (a b c u v w : ℝ) :
    a*(b*c-w*w)-u*(u*c-v*w)+v*(u*w-v*b) =
    a*b*c+2*u*v*w-a*w^2-b*v^2-c*u^2 := by ring

theorem planar (a b c d e f : ℝ) :
    let x := a^2+b^2
    let y := c^2+d^2
    let z := e^2+f^2
    let u := a*c+b*d
    let v := a*e+b*f
    let w := c*e+d*f
    x*y*z+2*u*v*w-x*w^2-y*v^2-z*u^2=0 := by
  dsimp
  ring

theorem tetra (q : ℝ) (h : 0 < q) :
    0 < q^3+2*(q/2)^3-3*q*(q/2)^2 := by
  convert half_pos (pow_pos h 3) using 1
  ring

theorem inversion (u v : ℝ) :
    (3*(5*u+10*v)-10*(u+3*v))/5=u ∧
    (5*(u+3*v)-(5*u+10*v))/5=v := by constructor <;> ring

theorem stress (u v : ℝ) :
    5*(14*u+21*v)=21*(5*u+10*v)-35*(u+3*v) := by ring

theorem bath (u v : ℝ) (hu : 0 < u) : 5*u/3+10*v < 5*u+10*v := by linarith

theorem insensitive (u v d : ℝ) :
    5*(14*u+21*(v+2*d))=21*(5*u+10*(v+d))-35*(u+3*v) := by ring

theorem oddKernel (w z : ℝ) (hz : z ≠ 0) (hne : z ≠ 1) :
    (-w)/(1/z-1)-w/(z-1)=w := by
  have h : z-1 ≠ 0 := sub_ne_zero.mpr hne
  have a : 1/z-1 ≠ 0 := by
    intro t
    have t' := (div_eq_iff hz).mp (sub_eq_zero.mp t)
    apply hne
    linarith
  rw [sub_eq_iff_eq_add, div_eq_iff a]
  field_simp
  ring

theorem color (n : ℤ) : (3*n)%3=0 := by omega

structure Patch where
  Event : Type
  before : Event → Event → Prop
  irrefl : ∀ i, ¬before i i
  trans : ∀ i j k, before i j → before j k → before i k
  density : ℝ
  H : ℝ
  e : ℝ
  G : ℝ
  rate : 0 < density
  expanding : 0 < H
  gravity : 0 < G
  -- Background and response assumptions. No field equation is inferred.
  Lambda : ℝ
  xi : ℝ
  mass : ℝ
  vacuum : Lambda = 3*H^2
  conformal : xi = 1/6
  massless : mass = 0
  W : Event → Event → ℂ
  herm : ∀ i j, W i j = star (W j i)
  positive : ∀ (n : ℕ) (i : Fin n → Event) (v : Fin n → ℂ),
    0 ≤ (∑ j, ∑ k, star (v j)*W (i j) (i k)*v k).re
  b2 : ℝ
  b3 : ℝ
  b4 : ℝ
  bandwidth : ℝ
  switch : 0 ≤ bandwidth
  densityProbe : b2 = H^2 + 3*bandwidth
  currentProbe : b3 = 5*H^2 + 10*bandwidth
  energyProbe : b4 = 14*H^2 + 21*bandwidth

theorem patchCheck (p : Patch) :
    (3*p.b3 - 10*p.b2)/5 = p.H^2 ∧ 5*p.b4 = 21*p.b3 - 35*p.b2 := by
  rw [p.densityProbe,p.currentProbe,p.energyProbe]
  exact ⟨(inversion _ _).1, stress _ _⟩

theorem shared (x y l m : ℝ) (a : l ∈ Set.Ioo 0 (min x y))
    (b : m ∈ Set.Ioo 0 (min x y)) (h : L349.F x y l = L349.F x y m) :
    l=m := L349.unique x y l m a b h

theorem change (x y l k : ℝ) (hl : 0 < l) (hx : l < x) (hy : l < y)
    (hk : k*l < 1) : 0 < 3*x*y-l^2-2*k*l*x*y := L349.curveSlope x y l k hl hx hy hk

end
end L350
#print axioms L350.rising
#print axioms L350.running
#print axioms L350.expansion
#print axioms L350.orderedPower
#print axioms L350.series
#print axioms L350.normCancel
#print axioms L350.scale
#print axioms L350.disjoint
#print axioms L350.lagRadius
#print axioms L350.staticClosure
#print axioms L350.gram3
#print axioms L350.planar
#print axioms L350.tetra
#print axioms L350.inversion
#print axioms L350.stress
#print axioms L350.bath
#print axioms L350.insensitive
#print axioms L350.oddKernel
#print axioms L350.color
#print axioms L350.patchCheck
#print axioms L350.shared
#print axioms L350.change
