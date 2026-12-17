import Mathlib.Data.Real.Archimedean
import Mathlib.Algebra.Group.Hom.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace Angular
noncomputable section

-- M(e) = 2 e eᵀ - 3 I in the transverse plane
def gram (x y a b : ℝ) :=
    (2*x^2-3)*(2*a^2-3)+2*(2*x*y)*(2*a*b)+(2*y^2-3)*(2*b^2-3)

theorem matrixElement (x y a b : ℝ) (h : x^2+y^2=1) (k : a^2+b^2=1) :
    gram x y a b = 6+4*(x*a+y*b)^2 := by
  unfold gram
  linear_combination -6*h-6*k

theorem diagonal (x y : ℝ) (h : x^2+y^2=1) : gram x y x y = 10 := by
  rw [matrixElement x y x y h h]
  rw [← sq, ← sq, h]
  norm_num

theorem projection (x y z : ℝ) (unit : x^2+y^2+z^2=1) :
    (1-x^2)*(1-y^2)=z^2+x^2*y^2 := by linear_combination -unit

-- z = |cos polar angle|, t = tan(2 azimuth). The chart has measure
-- dt / (π(1+t²)). Only a normalized change-of-scale law is needed.
def kernel (a t : ℝ) := a/(a^2+t^2)
def width (z : ℝ) := 2*z/(1+z^2)
def cross (z t : ℝ) := 10-4*z^2/(z^2+(1-z^2)^2*t^2/(4*(1+t^2)))

theorem fromProjection (x y z t u : ℝ) (p : 0<z)
    (coord : x^2*y^2=(1-z^2)^2*t^2/(4*(1+t^2)))
    (unit : x^2+y^2+z^2=1)
    (overlap : u^2*(1-x^2)*(1-y^2)=x^2*y^2) :
    6+4*u^2=cross z t := by
  rw [mul_assoc,projection x y z unit] at overlap
  unfold cross
  rw [← coord]
  have hn : 0<z^2+x^2*y^2 := by positivity
  rw [eq_sub_iff_add_eq, add_comm, ← eq_sub_iff_add_eq]
  rw [div_eq_iff hn.ne']
  linear_combination 4*overlap

theorem chart (z t : ℝ) (p : 0<z) :
    cross z t/(1+t^2)=10*kernel 1 t - 4*width z*kernel (width z) t := by
  unfold cross kernel width
  field_simp
  ring

-- I is integration against dt/π. Scale normalization follows by t = a u.
structure ChartRule (I : (ℝ → ℝ) → ℝ) : Prop where
  norm : ∀ a : ℝ, 0<a → I (kernel a)=1
  lin : ∀ c d : ℝ, ∀ f g : ℝ → ℝ,
    I (fun t => c*f t - d*g t) = c*I f - d*I g

def az (I : (ℝ → ℝ) → ℝ) (z : ℝ) :=
  I (fun t => cross z t/(1+t^2))

theorem azimuth (I : (ℝ → ℝ) → ℝ) (h : ChartRule I)
    (z : ℝ) (p : 0<z) : az I z = 10-4*width z := by
  have w : 0<width z := by unfold width; positivity
  unfold az
  have f := funext (fun t => chart z t p)
  rw [f,h.lin,h.norm _ one_pos,h.norm _ w]
  ring

-- An integral definition of natural log via the rectangle bounds on dx/x.
-- On any short polar segment, the corresponding log area has a quadratic error.
def LogArea (L : ℝ → ℝ) := L 1=0 ∧ ∀ a b : ℝ, 1≤a → a≤b →
    (b-a)/b ≤ L b-L a ∧ L b-L a ≤ (b-a)/a

theorem localArea (L : ℝ → ℝ) (l : LogArea L) (x y : ℝ)
    (lo : 0≤x) (xy : x≤y) (hi : y≤1) :
    |(y-x)*width y-(L (1+y^2)-L (1+x^2))| ≤ 5*(y-x)^2 := by
  obtain ⟨u,v⟩ := l.2 (1+x^2) (1+y^2) (by nlinarith) (by nlinarith)
  have e : (y-x)*width y-((1+y^2)-(1+x^2))/(1+y^2)=(y-x)^2/(1+y^2) := by
    unfold width; field_simp; ring
  have b : (y-x)^2/(1+y^2)≤(y-x)^2 := by
    apply div_le_self (sq_nonneg _) (by nlinarith)
  have a : 0≤(y-x)^2/(1+y^2) := by positivity
  have g : ((1+y^2)-(1+x^2))/(1+x^2)-((1+y^2)-(1+x^2))/(1+y^2)
      = (y-x)^2*(x+y)^2/((1+x^2)*(1+y^2)) := by field_simp; ring
  have d : (y-x)^2*(x+y)^2/((1+x^2)*(1+y^2)) ≤ 4*(y-x)^2 := by
    apply le_trans (div_le_self (by positivity) (by nlinarith [sq_nonneg (x*y)]))
    rw [mul_comm 4]
    apply mul_le_mul_of_nonneg_left _ (sq_nonneg _)
    nlinarith [mul_nonneg (show 0≤2-x-y by linarith) (show 0≤2+x+y by linarith)]
  rw [abs_le]
  constructor <;> linarith [sq_nonneg (y-x)]

inductive Tiles (f : ℝ → ℝ) (δ : ℝ) : ℝ → ℝ → ℝ → Prop
  | nil (x : ℝ) : Tiles f δ x x 0
  | add {x y z s : ℝ} (h : x<y) (d : y-x≤δ) (r : Tiles f δ y z s) :
      Tiles f δ x z ((y-x)*f y+s)

theorem tile (f : ℝ → ℝ) (d : ℝ) (hd : 0<d) (n : ℕ) (x : ℝ) :
    ∃ s, Tiles f d x (x+(n:ℝ)*d) s := by
  induction n generalizing x with
  | zero => exact ⟨0,by simpa using Tiles.nil (f:=f) (δ:=d) x⟩
  | succ n ih =>
    obtain ⟨s,hs⟩ := ih (x+d)
    rw [show x+((n+1:ℕ):ℝ)*d=(x+d)+n*d by push_cast; ring]
    exact ⟨_,Tiles.add (by linarith : x<x+d) (by linarith) hs⟩

theorem mesh (f : ℝ → ℝ) (n : ℕ) (h : 0<(n:ℝ)) :
    ∃ s, Tiles f (1/n) 0 1 s := by
  have p := tile f (1/n) (by positivity) n 0
  rw [show (0:ℝ)+n*(1/(n:ℝ))=1 by field_simp] at p
  exact p

theorem moments (α β : ℝ) (energy : α=4*β) (number : α=3*β) :
    α=0 ∧ β=0 := by constructor <;> linarith

theorem ends {f : ℝ → ℝ} {δ x y s : ℝ} (p : Tiles f δ x y s) : x≤y := by
  induction p with
  | nil => exact le_rfl
  | add h _ _ ih => exact le_trans h.le ih

theorem areaSum (I : (ℝ → ℝ) → ℝ) (h : ChartRule I) (L : ℝ → ℝ) (l : LogArea L)
    {δ x y s : ℝ} (p : Tiles (az I) δ x y s) (lo : 0≤x) (hi : y≤1) :
    |s-(10*(y-x)-4*(L (1+y^2)-L (1+x^2)))| ≤ 20*δ*(y-x) := by
  induction p with
  | nil => simp
  | @add x y z s b d r ih =>
    rw [azimuth I h y (lt_of_le_of_lt lo b)]
    have a := localArea L l x y lo b.le (le_trans (ends r) hi)
    have c := ih (le_trans lo b.le) hi
    rw [abs_le] at a c ⊢
    constructor <;> nlinarith [a.1,a.2,c.1,c.2,mul_le_mul_of_nonneg_right d (sub_nonneg.mpr b.le)]

theorem sphere (I : (ℝ → ℝ) → ℝ) (h : ChartRule I) (L : ℝ → ℝ) (l : LogArea L)
    {δ s : ℝ} (p : Tiles (az I) δ 0 1 s) :
    |s-(10-4*L 2)| ≤ 20*δ := by
  have b := areaSum I h L l p (le_refl _) (le_refl _)
  norm_num [l.1] at b
  exact b

-- Real and imaginary parts of the three incident amplitudes.
def overlap (a b c : ℝ) := 2*(a*b+b*c+c*a)
def power (a b c : ℝ) := a^2+b^2+c^2

theorem integrated (a b c d e f t : ℝ) :
    10*(power a b c + power d e f)+(10-4*t)*(overlap a b c + overlap d e f) =
    4*t*(power a b c + power d e f)+(10-4*t)*((a+b+c)^2+(d+e+f)^2) := by
  unfold overlap power
  ring

theorem angularAverage (I : (ℝ → ℝ) → ℝ) (h : ChartRule I) (L : ℝ → ℝ) (l : LogArea L)
    {δ s : ℝ} (p : Tiles (az I) δ 0 1 s) (a b c d e f : ℝ) :
    |10*(power a b c+power d e f)+s*(overlap a b c+overlap d e f)-
      (4*L 2*(power a b c+power d e f)+(10-4*L 2)*((a+b+c)^2+(d+e+f)^2))|
      ≤ 20*δ*|overlap a b c+overlap d e f| := by
  rw [← integrated, show ∀ x y : ℝ, x+s*y-(x+(10-4*L 2)*y)=(s-(10-4*L 2))*y from
    fun x y => by ring,abs_mul]
  exact mul_le_mul_of_nonneg_right (sphere I h L l p) (abs_nonneg _)

-- Right-polar integral after applying the azimuthal chart rule.
def IsPolarAverage (I : (ℝ → ℝ) → ℝ) (p q result : ℝ) : Prop :=
  ∀ ε : ℝ, 0<ε → ∃ δ : ℝ, 0<δ ∧ ∀ s : ℝ, Tiles (az I) δ 0 1 s →
    |10*p+s*q-result| < ε

theorem exactAverage (I : (ℝ → ℝ) → ℝ) (h : ChartRule I) (L : ℝ → ℝ) (l : LogArea L)
    (a b c d e f : ℝ) :
    IsPolarAverage I (power a b c+power d e f) (overlap a b c+overlap d e f)
      (4*L 2*(power a b c+power d e f)+(10-4*L 2)*((a+b+c)^2+(d+e+f)^2)) := by
  intro ε pos
  let u := |overlap a b c+overlap d e f|
  have hn : 0≤u := abs_nonneg _
  let δ := ε/(20*(u+1))
  have hd : 0<δ := by unfold δ; positivity
  refine ⟨δ, hd, ?_⟩
  intro s r
  apply lt_of_le_of_lt (angularAverage I h L l r a b c d e f)
  have hs : δ*(20*(u+1))=ε := div_mul_cancel₀ ε (by positivity)
  change 20*δ*u < ε
  linarith

theorem uniqueAverage (I : (ℝ → ℝ) → ℝ) (p q x y : ℝ)
    (hx : IsPolarAverage I p q x) (hy : IsPolarAverage I p q y) : x=y := by
  by_contra ne
  have a := abs_pos.mpr (sub_ne_zero.mpr ne)
  obtain ⟨u,hu,fu⟩ := hx (|x-y|/2) (by positivity)
  obtain ⟨v,hv,fv⟩ := hy (|x-y|/2) (by positivity)
  have m : 0<min u v := lt_min hu hv
  obtain ⟨n,hn⟩ := exists_nat_gt (1/(min u v))
  have hn' := lt_trans (by positivity : (0:ℝ)<1/(min u v)) hn
  have le : 1/(n:ℝ) ≤ min u v := by
    rw [div_le_iff₀ hn',mul_comm]
    exact ((div_lt_iff₀ m).mp hn).le
  obtain ⟨s,hs⟩ := mesh (az I) n hn'
  have widen : ∀ {g : ℝ → ℝ} {d a b r w : ℝ}, Tiles g d a b r → d≤w → Tiles g w a b r := by
    intro g d a b r w h l
    induction h with
    | nil => exact Tiles.nil _
    | add h c _ ih => exact Tiles.add h (le_trans c l) ih
  have i := abs_lt.mp (fu s (widen hs (le_trans le (min_le_left _ _))))
  have j := abs_lt.mp (fv s (widen hs (le_trans le (min_le_right _ _))))
  have k : |x-y| < |x-y| := abs_lt.mpr (by constructor <;> linarith [i.1,i.2,j.1,j.2])
  exact lt_irrefl _ k
end
end Angular
#print axioms Angular.matrixElement
#print axioms Angular.diagonal
#print axioms Angular.projection
#print axioms Angular.fromProjection
#print axioms Angular.chart
#print axioms Angular.azimuth
#print axioms Angular.localArea
#print axioms Angular.ends
#print axioms Angular.areaSum
#print axioms Angular.sphere
#print axioms Angular.integrated
#print axioms Angular.angularAverage
#print axioms Angular.tile
#print axioms Angular.mesh
#print axioms Angular.moments
#print axioms Angular.exactAverage
#print axioms Angular.uniqueAverage
