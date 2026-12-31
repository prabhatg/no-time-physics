import Mathlib
namespace L503

inductive Move where
  | x (a : ℤ)
  | y (a : ℤ)
  | z (a : ℤ)
structure State where
  x : ℤ
  y : ℤ
  z : ℤ
  area : ℤ
def add (m : Move) (s : State) : State :=
  match m with
  | .x a => ⟨s.x+a,s.y,s.z,s.area+a*(s.y-s.z)⟩
  | .y a => ⟨s.x,s.y+a,s.z,s.area+a*(s.z-s.x)⟩
  | .z a => ⟨s.x,s.y,s.z+a,s.area+a*(s.x-s.y)⟩
def score (w : List Move) := w.foldr add (⟨0,0,0,0⟩ : State)
def gap (s : State) := s.x*s.y+s.y*s.z+s.z*s.x-s.area
theorem evenGap (w : List Move) : ∃ u : ℤ, gap (score w) = 2*u := by
  induction w with
  | nil => exact ⟨0,by rfl⟩
  | cons m w ih =>
    obtain ⟨u,hu⟩ := ih
    change ∃ v : ℤ, gap (add m (score w)) = 2*v
    unfold gap at hu
    cases m with
    | x a =>
      refine ⟨u+a*(score w).z, ?_⟩
      simp only [gap,add]
      linear_combination hu
    | y a =>
      refine ⟨u+a*(score w).x, ?_⟩
      simp only [gap,add]
      linear_combination hu
    | z a =>
      refine ⟨u+a*(score w).y, ?_⟩
      simp only [gap,add]
      linear_combination hu
theorem wordBound (w : List Move) (hx : (score w).x=1)
    (hy : (score w).y=1) (hz : (score w).z=1) :
    (score w).area ≤ -1 ∨ 1 ≤ (score w).area := by
  obtain ⟨v,h⟩ := evenGap w
  unfold gap at h
  rw [hx,hy,hz] at h
  omega
theorem xyz : (score [.x 1,.y 1,.z 1]).area = 1 := by rfl
theorem reverseXYZ : (score [.z 1,.y 1,.x 1]).area = -1 := by rfl
theorem palindrome : score [.x 1,.y 1,.z 2,.y 1,.x 1] = ⟨2,2,2,0⟩ := by rfl
theorem triple : (score [.x 1,.y 1,.x (-1),.y (-1),.x 1,.y 1,.z 1]).area = 3 := by rfl

variable (a b c d e f g h k l m n p q r s t u v x y z : ℝ)
theorem blockTrace : (a*b+(a*c-x*y*z)+b*c)-(a*b+(a*c+x*y*z)+b*c) = -2*x*y*z := by ring
theorem degeneracy (h1 : x≠0) (h2 : y≠0) (h3 : z≠0) :
    a*b+a*c+b*c-x*y*z ≠ a*b+a*c+b*c+x*y*z := by
  have ht := mul_ne_zero (mul_ne_zero h1 h2) h3
  intro he
  apply ht
  linarith
theorem halfPhase : ((a+b)-(a-b))/2=b := by ring
theorem cubicOdd : (-x)*(-y)*(-z)= -(x*y*z) := by ring
theorem sineGap : (a-b)^2-(a+b)^2= -4*a*b := by ring
theorem signedDrift : (a*k+b*k^2)-(a*k-b*k^2)=2*b*k^2 := by ring
theorem normBound (hp : 0<p) (hr : 0<r)
    (h1 : a ≤ p*b^2) (h2 : r*c^2 ≤ a) : r*c^2 ≤ p*b^2 := h2.trans h1
theorem axisBound (h1 : x^2+y^2+z^2=1) : 27*(x*y*z)^2 ≤ 1 := by
  have hh : 4*x^2*y^2 ≤ (1-z^2)^2 := by
    have hxy : 1-z^2=x^2+y^2 := by linarith
    rw [hxy]
    nlinarith [sq_nonneg (x^2-y^2)]
  have hz : 4-3*z^2 ≥ 0 := by nlinarith [sq_nonneg x,sq_nonneg y]
  nlinarith [mul_le_mul_of_nonneg_right hh (sq_nonneg z),
    mul_nonneg (sq_nonneg (1-3*z^2)) hz]
theorem contactScalar (ha : a≠0) (hf : a*a=a) : a=1 := by
  apply mul_left_cancel₀ ha
  simpa using hf
theorem echoRecover (ha : a≠0) (hb : b≠0) (hc : c≠0) :
    (c*a/b)*(a*b/c)=a^2 := by field_simp <;> ring
theorem diagonalContact (ha : a>0) (hb : b>0) (hc : c>0)
    (h1 : a=b*c) (h2 : b=c*a) (h3 : c=a*b) : a=1 := by
  have ht : a^2=1 := by
    apply mul_right_cancel₀ hb.ne'
    calc
      a^2*b = (a*b)*a := by ring
      _ = c*a := by rw [← h3]
      _ = 1*b := by rw [← h2,one_mul]
  nlinarith
theorem echoScale (hp : p≠0) (hq : q≠0) (hr : r≠0) :
    (p*q/r)*(q*r/p)=q^2 := by field_simp <;> ring
theorem scalarMetric (ha : a^2=b^2) (hb : c^2=d^2) (hc : (a+c)^2=(b+d)^2) :
    a*c=b*d := by nlinarith
theorem travel (hp : p>0) (hr : r>0) : (p/r)*(r/p)=1 := by field_simp
theorem commutingKernel (ha : a≠0) : b*a-a*b=0 ∧ (b≠0 ∨ a≠0) := by
  exact ⟨by ring, Or.inr ha⟩
theorem crossSkew : x*(b*z-c*y)+y*(c*x-a*z)+z*(a*y-b*x)=0 := by ring
theorem crossNorm : (b*z-c*y)^2+(c*x-a*z)^2+(a*y-b*x)^2 =
    (a^2+b^2+c^2)*(x^2+y^2+z^2)-(a*x+b*y+c*z)^2 := by ring
theorem noKernelPlane (ha : a≠0) (hb : b≠0)
    (hu : u*a+v*b=0) (hv : u*c+v*d=0) (hi : a*d-b*c≠0) :
    u=0 ∧ v=0 := by
  have h1 : (a*d-b*c)*u=0 := by linear_combination d*hu-b*hv
  have h2 : (a*d-b*c)*v=0 := by linear_combination a*hv-c*hu
  exact ⟨(mul_eq_zero.mp h1).resolve_left hi,(mul_eq_zero.mp h2).resolve_left hi⟩
theorem weightSum (N : ℕ) : (∑ i ∈ Finset.range N, (2*i+1))=N^2 := by
  induction N with
  | zero => simp
  | succ t ht => rw [Finset.sum_range_succ,ht]; ring
theorem singleUnit (N K : ℕ) (hN : N>0) (h : N^2 + K = 1) :
    N=1 ∧ K=0 := by
  have : N^2 ≤ 1 := by omega
  have : N ≤ 1 := by nlinarith
  simp [show N=1 by omega] at h
  exact ⟨by omega,by omega⟩
theorem traceShape (ht : x+y+z=0) :
    (x-y)^2+4*(a^2+b^2+c^2) =
    2*(x^2+y^2+z^2+2*(a^2+b^2+c^2))-3*z^2 := by
  have hz : z= -x-y := by linarith
  rw [hz]
  ring
theorem visible (hr : 4*z^2 ≤ s^2) (ht : x+y+z=0)
    (hn : 2*(x^2+y^2+z^2+2*(a^2+b^2+c^2))=s^2) :
    s^2 ≤ 4*((x-y)^2+4*(a^2+b^2+c^2)) := by
  rw [traceShape a b c x y z ht,hn]
  linarith
theorem bracketCost (ha : a≠0) (hb : b≠0) (hc : c≠0)
    (hp : p=b*c/a) (hq : q=c*a/b) (hr : r=a*b/c) :
    p*q=c^2 ∧ q*r=a^2 ∧ r*p=b^2 := by
  rw [hp,hq,hr]
  refine ⟨?_,?_,?_⟩ <;> field_simp <;> ring
theorem singletLeak :
    ((x-a)^2+(y-b)^2+(z-c)^2) = x^2+y^2+z^2+(a^2+b^2+c^2)-2*(x*a+y*b+z*c) := by ring
theorem matched (h1 : (x-a)^2+(y-b)^2+(z-c)^2=0) :
    x=a ∧ y=b ∧ z=c := by
  have hx : (x-a)^2=0 := by nlinarith [sq_nonneg (y-b),sq_nonneg (z-c)]
  have hy : (y-b)^2=0 := by nlinarith [sq_nonneg (z-c)]
  have hz : (z-c)^2=0 := by linarith
  exact ⟨sub_eq_zero.mp (sq_eq_zero_iff.mp hx),sub_eq_zero.mp (sq_eq_zero_iff.mp hy),sub_eq_zero.mp (sq_eq_zero_iff.mp hz)⟩
theorem oneOrder (h : a^2+b^2=1) :
    (a*x)^2+(b*x+y)^2+z^2=x^2+y^2+z^2+2*b*x*y := by
  linear_combination x^2*h
theorem twoOrder (h : a^2+b^2=1) :
    (a*x)^2+y^2+z^2=x^2+y^2+z^2-b^2*x^2 := by
  linear_combination x^2*h
theorem tripleAxis (h : x^2+y^2+z^2=1) :
    3*(x^2*y^2+y^2*z^2+z^2*x^2) ≤ 1 := by
  have hh : (x^2+y^2+z^2)^2=1 := by rw [h]; norm_num
  nlinarith [sq_nonneg (x^2-y^2), sq_nonneg (y^2-z^2), sq_nonneg (z^2-x^2)]
theorem modCube (j : ℤ) : 6 ∣ j^3-j := by
  have hh : ∀ x : ZMod 6, x^3-x=0 := by decide
  apply (ZMod.intCast_zmod_eq_zero_iff_dvd (j^3-j) 6).mp
  push_cast
  exact hh _
theorem prefixEven (j : ℤ) : 2 ∣ j-j^2 := by
  have hh : ∀ x : ZMod 2, x-x^2=0 := by decide
  apply (ZMod.intCast_zmod_eq_zero_iff_dvd (j-j^2) 2).mp
  push_cast
  exact hh _
def parityScore (j : ℤ) (s : State) := (j-1)*s.x*s.y
def triples (j : ℤ) : List Move → ℤ
  | [] => 0
  | .x q :: w => triples j w + q*(score w).y*(j-(score w).y)
  | .y q :: w => triples j w + q*(score w).x*(j-(score w).x)
  | .z _ :: w => triples j w
theorem tripleParity (j : ℤ) (w : List Move) :
    ∃ t : ℤ, triples j w - parityScore j (score w) = 2*t := by
  induction w with
  | nil => exact ⟨0, by simp [triples, parityScore,score]⟩
  | cons a w ih =>
    obtain ⟨t,ht⟩ := ih
    change ∃ u : ℤ, triples j (a::w) - parityScore j (add a (score w)) = 2*u
    unfold parityScore at ht
    cases a with
    | x q =>
      obtain ⟨p,hp⟩ := prefixEven (score w).y
      refine ⟨t+q*p,?_⟩
      simp only [triples, parityScore, add]
      linear_combination ht + q*hp
    | y q =>
      obtain ⟨p,hp⟩ := prefixEven (score w).x
      refine ⟨t+q*p,?_⟩
      simp only [triples, parityScore, add]
      linear_combination ht + q*hp
    | z q => exact ⟨t,ht⟩
theorem twelve (j : ℤ) (w : List Move)
    (hx : (score w).x=j) (hy : (score w).y=j)
    (cancel : j^3=3*triples j w) : 12 ∣ 2*j := by
  obtain ⟨t,ht⟩ := tripleParity j w
  unfold parityScore at ht
  rw [hx,hy] at ht
  obtain ⟨p,hp⟩ := prefixEven j
  obtain ⟨v,hv⟩ := modCube j
  refine ⟨t-j*p-v,?_⟩
  linear_combination 6*ht - 6*j*hp - 2*hv + 2*cancel
theorem realized : triples 6 (List.flatten (List.replicate 4
    [Move.x 1,.y 1,.z 1,.z 1,.y 1,.x 1]) ++ [.x (-2),.y (-2),.z (-2)]) = 72 := by
  decide
end L503
#print axioms L503.evenGap
#print axioms L503.wordBound
#print axioms L503.xyz
#print axioms L503.reverseXYZ
#print axioms L503.palindrome
#print axioms L503.triple
#print axioms L503.blockTrace
#print axioms L503.degeneracy
#print axioms L503.halfPhase
#print axioms L503.cubicOdd
#print axioms L503.sineGap
#print axioms L503.signedDrift
#print axioms L503.normBound
#print axioms L503.axisBound
#print axioms L503.contactScalar
#print axioms L503.echoRecover
#print axioms L503.diagonalContact
#print axioms L503.echoScale
#print axioms L503.scalarMetric
#print axioms L503.travel
#print axioms L503.commutingKernel
#print axioms L503.crossSkew
#print axioms L503.crossNorm
#print axioms L503.noKernelPlane
#print axioms L503.weightSum
#print axioms L503.singleUnit
#print axioms L503.traceShape
#print axioms L503.visible
#print axioms L503.bracketCost
#print axioms L503.singletLeak
#print axioms L503.matched
#print axioms L503.oneOrder
#print axioms L503.twoOrder
#print axioms L503.tripleAxis
#print axioms L503.modCube
#print axioms L503.prefixEven
#print axioms L503.tripleParity
#print axioms L503.twelve
#print axioms L503.realized
