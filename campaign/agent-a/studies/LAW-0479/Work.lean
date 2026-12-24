import Mathlib
namespace L479

theorem shift (a s b r : ℝ) :
    ((a+b-s)^2 + r*s^2) - ((a-s)^2 + r*s^2) = 2*b*(a-s)+b^2 := by ring

theorem area (x y h : ℝ) (hh : h ≠ 0) (he : h*x-h*y=0) : x=y := by
  apply mul_left_cancel₀ hh
  exact sub_eq_zero.mp he

theorem displaced (x y h d : ℝ) (he : (h+d)*x-h*y=0) :
    h*(y-x)=d*x := by linarith

theorem stable (a s d : ℝ) (hd : 0 < d) (h : a ≠ 0 ∨ s ≠ 0) :
    0 < (a-s)^2+d*s^2 := by
  by_cases hs : s = 0
  · have ha := h.resolve_right (not_not.mpr hs)
    rw [hs]
    simpa using sq_pos_of_ne_zero ha
  · exact add_pos_of_nonneg_of_pos (sq_nonneg _) (mul_pos hd (sq_pos_of_ne_zero hs))

theorem poles (z : ℝ) :
    (1-z)*(2-z)-1=z^2-3*z+1 := by ring

theorem inverseRow (q d : ℝ) :
    (q+1)*(q+1+d)-1=q^2+(2+d)*q+d := by ring

theorem portal (x y c s : ℝ) :
    (s^2*x+c^2*y)*(c^2*x+s^2*y)-(s*c*(x-y))^2=(s^2+c^2)^2*x*y := by ring

theorem sameAuto (c s x y : ℝ) :
    c^2*x+(-s)^2*y=c^2*x+s^2*y := by ring

theorem loss (c s g : ℝ) (hn : c^2+s^2=1) :
    (c*g)^2+(-s*g)^2=g^2 := by
  linear_combination g^2 * hn

theorem shape (a b u v : ℝ) :
    (a*u-b*v)^2-(a-b)*(a*u^2-b*v^2)=a*b*(u-v)^2 := by ring

theorem removeOffset (a b u v z : ℝ) :
    (z+a-b)-(z+a*u-b*v)=a*(1-u)-b*(1-v) := by ring

theorem tile (t : ℝ) (n : ℕ) :
    (1-t)^2 * (∑ j ∈ Finset.range n, ((j:ℝ)+1)*t^j) =
      1-((n:ℝ)+1)*t^n+n*t^(n+1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, mul_add, ih]
    push_cast
    simp only [pow_succ]
    ring

theorem equalAreas (r a b x y : ℝ) (h : (r-a)*x=(r+b)*y) :
    r*(x-y)=a*x+b*y := by linarith

theorem spatial (q u v x y : ℝ)
    (hx : (q+u)*x=1) (hy : (q+v)*y=1) :
    q*(x-y)=v*y-u*x := by linarith

end L479
#print axioms L479.shift
#print axioms L479.area
#print axioms L479.displaced
#print axioms L479.stable
#print axioms L479.poles
#print axioms L479.inverseRow
#print axioms L479.portal
#print axioms L479.sameAuto
#print axioms L479.loss
#print axioms L479.shape
#print axioms L479.removeOffset
#print axioms L479.tile
#print axioms L479.equalAreas
#print axioms L479.spatial
