import Mathlib

noncomputable section
namespace L384

def lens (d : ℝ) := 1 - 3*d/4 + d^3/16

theorem lens_factor (x y : ℝ) :
    lens x - lens y = (y-x)*(12-x^2-x*y-y^2)/16 := by unfold lens; ring

theorem lens_decreasing (x y : ℝ) (hx : 0 ≤ x) (h : x < y) (hy : y ≤ 2) :
    lens y < lens x := by
  have a : x^2 < 4 := by nlinarith
  have b : y^2 ≤ 4 := by nlinarith
  have c : x*y ≤ 4 := by nlinarith
  apply sub_pos.mp
  rw [lens_factor]
  exact div_pos (mul_pos (by linarith) (by linarith)) (by norm_num)

theorem lens_unique (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (ax : x ≤ 2) (ay : y ≤ 2) (h : lens x = lens y) : x = y := by
  rcases lt_trichotomy x y with a | a | a
  · exact False.elim ((lens_decreasing x y hx a ay).ne h.symm)
  · exact a
  · exact False.elim ((lens_decreasing y x hy a ax).ne h)

theorem lens_shift (r d : ℝ) (hr : r ≠ 0) :
    16*r^3*lens (d/r) = (4*r+d)*(2*r-d)^2 := by
  unfold lens
  field_simp
  <;> ring

theorem clock_gap (a b u k : ℝ) : k*(b-u)-k*(a-u)=k*(b-a) := by ring

theorem clock_ratio (a b c u k : ℝ) (hk : k ≠ 0) :
    (k*(b-u)-k*(a-u))/(k*(c-u)-k*(a-u))=(b-a)/(c-a) := by
  rw [clock_gap,clock_gap,mul_div_mul_left _ _ hk]

theorem cubert_control (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    |x-y|*y^2 ≤ |x^3-y^3| := by
  rw [show x^3-y^3=(x-y)*(x^2+x*y+y^2) by ring, abs_mul]
  apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
  exact le_trans (by nlinarith : y^2 ≤ x^2+x*y+y^2) (le_abs_self _)

theorem central_moment (t m w : ℝ) :
    (t-w)^3 = (t-m)^3 - 3*(t-m)^2*(w-m)+3*(t-m)*(w-m)^2-(w-m)^3 := by ring

theorem spatial_scale (d r k : ℝ) (hk : k ≠ 0) :
    lens ((k*d)/(k*r)) = lens (d/r) := by rw [mul_div_mul_left _ _ hk]

theorem density_copy (a r l : ℝ) (hl : l ≠ 0) :
    (r/l^4)*(l*a)^4=r*a^4 := by field_simp <;> ring

theorem bin_measure (a b : ℝ) :
    (1-a)^4-(1-b)^4 = (b-a)*((1-a)^3+(1-a)^2*(1-b)+(1-a)*(1-b)^2+(1-b)^3) := by ring

theorem weighted_integrand (u q : ℝ) (h : u ≠ 1) :
    q*(1-u)^3 * (6*u/(1-u)^2) = 6*u*(1-u)*q := by
  have z : 1-u ≠ 0 := sub_ne_zero.mpr (Ne.symm h)
  field_simp
  <;> ring

theorem variance_integrand (u q : ℝ) (h : u ≠ 1) :
    q*(1-u)^3 * (6*u/(1-u)^2)^2 = 36*u^2*q/(1-u) := by
  have z : 1-u ≠ 0 := sub_ne_zero.mpr (Ne.symm h)
  field_simp
  <;> ring

theorem gain (a b c d x y z w : ℝ) (ha : a ≠ 0) (hb : b ≠ 0)
    (hc : c ≠ 0) (hd : d ≠ 0) :
    (a*c*x)*(b*d*y)/((a*d*z)*(b*c*w))=x*y/(z*w) := by
  rw [show a*c*x*(b*d*y)=a*b*c*d*(x*y) by ring,
      show a*d*z*(b*c*w)=a*b*c*d*(z*w) by ring]
  exact mul_div_mul_left _ _ (by positivity)

theorem odd_deficit (x y : ℝ) :
    (x^2+y^2)/2 - ((x+y)/2)^2 = ((x-y)/2)^2 := by ring

theorem moment_bound (x y : ℝ) : ((x+y)/2)^2 ≤ (x^2+y^2)/2 := by
  nlinarith [sq_nonneg (x-y)]

theorem correction (a b w : ℝ) (ha : a ≠ 0) (hb : b ≠ 0) (hw : w ≠ 0) :
    (w/(a*b))*(1/w)=1/(a*b) := by field_simp

theorem charge_transport (a b c u v : ℂ) (hb : b ≠ 0) :
    (a*u/b)*(b*v/c)=a*(u*v)/c := by
  rw [← mul_div_assoc]
  congr 1
  field_simp
  <;> ring

structure Mat where
  a : ℝ
  b : ℝ
  c : ℝ
  d : ℝ

def prodM (x y : Mat) : Mat :=
  ⟨x.a*y.a+x.b*y.c, x.a*y.b+x.b*y.d, x.c*y.a+x.d*y.c, x.c*y.b+x.d*y.d⟩
def mirror (x : Mat) : Mat := ⟨x.d,x.b,x.c,x.a⟩
def det (x : Mat) : ℝ := x.a*x.d-x.b*x.c
def energy (x : Mat) : ℝ := x.a^2+x.b^2+x.c^2+x.d^2
def chain : List Mat → Mat
  | [] => ⟨1,0,0,1⟩
  | x::xs => prodM (chain xs) x

theorem prod_assoc (x y z : Mat) : prodM (prodM x y) z = prodM x (prodM y z) := by
  simp only [prodM, Mat.mk.injEq]
  exact ⟨by ring,by ring,by ring,by ring⟩

theorem reverse_product (x y : Mat) : mirror (prodM x y) = prodM (mirror y) (mirror x) := by
  simp [mirror,prodM, mul_comm, add_comm]

theorem append_one (xs : List Mat) (y : Mat) :
    chain (xs ++ [y]) = prodM y (chain xs) := by
  induction xs with
  | nil => simp [chain,prodM]
  | cons x xs ih => simp only [List.cons_append,chain,ih,prod_assoc]

theorem reversed (xs : List Mat) :
    chain (xs.reverse.map mirror) = mirror (chain xs) := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [List.reverse_cons,List.map_append,List.map_cons,List.map_nil,
      append_one,chain,reverse_product,ih]

theorem same_impulse (xs : List Mat) :
    (chain (xs.reverse.map mirror)).b = (chain xs).b := by rw [reversed]; rfl

theorem diagonal_swap (xs : List Mat) :
    (chain (xs.reverse.map mirror)).d = (chain xs).a := by rw [reversed]; rfl

theorem same_energy (xs : List Mat) :
    energy (chain (xs.reverse.map mirror)) = energy (chain xs) := by
  rw [reversed]
  simp only [energy,mirror]
  ring

theorem det_product (x y : Mat) : det (prodM x y)=det x * det y := by
  simp only [det, prodM]
  ring

theorem wronskian (xs : List Mat) (h : ∀ x ∈ xs, det x = 1) :
    det (chain xs) = 1 := by
  induction xs with
  | nil => norm_num [chain, det]
  | cons x xs ih =>
    rw [chain, det_product,h x (by simp),ih (fun y hy => h y (by simp [hy])),one_mul]

theorem switch (s : ℝ) (hs : s^2=1/2) :
    prodM ⟨s,s/2,-2*s,s⟩ ⟨s,s,-s,s⟩ = ⟨1/4,3/4,-3/2,-1/2⟩ := by
  simp only [prodM, Mat.mk.injEq]
  exact ⟨by nlinarith, by nlinarith, by nlinarith, by nlinarith⟩

end L384
#print axioms L384.lens_factor
#print axioms L384.lens_decreasing
#print axioms L384.lens_unique
#print axioms L384.lens_shift
#print axioms L384.clock_gap
#print axioms L384.clock_ratio
#print axioms L384.cubert_control
#print axioms L384.central_moment
#print axioms L384.spatial_scale
#print axioms L384.density_copy
#print axioms L384.bin_measure
#print axioms L384.weighted_integrand
#print axioms L384.variance_integrand
#print axioms L384.gain
#print axioms L384.odd_deficit
#print axioms L384.moment_bound
#print axioms L384.correction
#print axioms L384.charge_transport
#print axioms L384.prod_assoc
#print axioms L384.reverse_product
#print axioms L384.append_one
#print axioms L384.reversed
#print axioms L384.same_impulse
#print axioms L384.diagonal_swap
#print axioms L384.same_energy
#print axioms L384.det_product
#print axioms L384.wronskian
#print axioms L384.switch
