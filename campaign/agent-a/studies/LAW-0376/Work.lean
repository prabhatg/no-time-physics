import Mathlib
noncomputable section
namespace L376
open Finset

-- Signs of ports may be reversed before using this one-sided estimate.
theorem stability (s : Finset ℕ) (u v t e : ℕ → ℝ) (B : ℝ)
    (hu : ∑ i ∈ s, (u i)^2 = 1) (hv : ∑ i ∈ s, (v i)^2 = 1)
    (hb : 0 ≤ B)
    (he : ∀ i ∈ s, (e i)^2 ≤ B*(1-(t i)^2)) :
    (∑ i ∈ s, (u i*e i)*v i)^2 ≤
      2*B*(1-∑ i ∈ s, u i*v i*t i) := by
  have a := sum_mul_sq_le_sq_mul_sq s (fun i => u i*e i) v
  rw [hv, mul_one] at a
  apply a.trans
  have c : ∀ i ∈ s, (u i*e i)^2 ≤
      B*((u i)^2 + (v i)^2 - 2*(u i*v i*t i)) := by
    intro i hi
    nlinarith only [mul_le_mul_of_nonneg_left (he i hi) (sq_nonneg (u i)),
      mul_nonneg hb (sq_nonneg (v i-u i*t i))]
  have d := sum_le_sum c
  rw [←mul_sum,sum_sub_distrib,sum_add_distrib,←mul_sum,hu,hv] at d
  linarith

theorem support (s : Finset ℕ) (u v t : ℕ → ℝ)
    (hu : ∑ i ∈ s, (u i)^2 = 1) (hv : ∑ i ∈ s, (v i)^2 = 1)
    (ht : ∀ i ∈ s, (t i)^2 ≤ 1) :
    ∑ i ∈ s, u i*v i*t i ≤ 1 := by
  have h : ∀ i ∈ s, 2*(u i*v i*t i) ≤ (u i)^2 + (v i)^2 := by
    intro i hi
    nlinarith only [sq_nonneg (v i-u i*t i),
      mul_le_mul_of_nonneg_left (ht i hi) (sq_nonneg (u i))]
  have r := sum_le_sum h
  rw [←mul_sum,sum_add_distrib,hu,hv] at r
  linarith

def T (x : ℝ) := 4*((5-x)/4)^3-3*((5-x)/4)
def P (x : ℝ) := (x-1)*(x-3)*(x-7)*(x-9)
def D (a : ℝ) := (a+1)*(a+3)*(a+7)*(a+9)
theorem expandT (x : ℝ) :
    T x = 65/16 + (-63/16)*x+(15/16)*x^2+(-1/16)*x^3 := by unfold T; ring
theorem band (x : ℝ) (h : 1 ≤ x) (j : x ≤ 9) : (T x)^2 ≤ 1 := by
  have b : 1-(T x)^2=(x-1)*(9-x)*((x-3)*(x-7))^2/256 := by unfold T; ring
  exact sub_nonneg.mp (b.symm ▸ (show 0 ≤ (x-1)*(9-x)*((x-3)*(x-7))^2/256 from
    div_nonneg (mul_nonneg (mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr j))
      (sq_nonneg _)) (by norm_num)))
theorem extrema (x : ℝ) :
    (P x)^2=256*(x-1)*(9-x)*(1-(T x)^2) := by unfold T P; ring
theorem rationalMax (x a : ℝ) :
    (a+1)*(a+9)*(x-1)*(9-x) ≤ 16*(x+a)^2 := by
  nlinarith only [sq_nonneg ((a+5)*x-5*a-9)]
theorem remBound (x a : ℝ) (h : 1 ≤ x) (k : x ≤ 9) :
    (a+1)*(a+9)*(P x)^2 ≤ 4096*(x+a)^2*(1-(T x)^2) := by
  rw [extrema]
  nlinarith only [mul_le_mul_of_nonneg_right (rationalMax x a)
      (sub_nonneg.mpr (band x h k))]
theorem interp (x a : ℝ) :
    x*D a+a*P x = (x+a)*(189+(a^3+20*a^2+130*a)*x+
       (-a^2-20*a)*x^2+a*x^3) := by unfold D P; ring
theorem moment (s : Finset ℕ) (c x : ℕ → ℝ)
    (f g h j : ℝ)
    (h1 : ∑ i ∈ s, c i*x i=0)
    (h2 : ∑ i ∈ s, c i*(x i)^2=0)
    (h3 : ∑ i ∈ s, c i*(x i)^3=0) :
    (∑ i ∈ s, c i*(f+g*x i+h*(x i)^2+j*(x i)^3)) =
        f*∑ i ∈ s, c i := by
  simp_rw [show ∀ i, c i*(f+g*x i+h*(x i)^2+j*(x i)^3)=
    f*c i+g*(c i*x i)+h*(c i*(x i)^2)+j*(c i*(x i)^3) by intro i; ring]
  rw [sum_add_distrib,sum_add_distrib,sum_add_distrib,←mul_sum,←mul_sum,
      ←mul_sum,←mul_sum,h1,h2,h3]
  ring
theorem spectral3 (s : Finset ℕ) (c x : ℕ → ℝ)
    (h1 : ∑ i ∈ s, c i*x i=0)
    (h2 : ∑ i ∈ s, c i*(x i)^2=0)
    (h3 : ∑ i ∈ s, c i*(x i)^3=0) :
    (∑ i ∈ s, c i*T (x i))=65/16 * ∑ i ∈ s, c i := by
  simp_rw [expandT]
  exact moment s c x _ _ _ _ h1 h2 h3
theorem exactShift (r y b : ℝ) (h : 65*r=16)
    (e : (y-189/640*r)^2 ≤ 2*b*(1-65/16*r)) :
    y=189/640*r := by
  rw [show 1-65/16*r=0 by linarith,mul_zero] at e
  nlinarith
theorem exactD : D 1=640 ∧ D 4=5005 := by norm_num [D]
theorem graphBound (x : ℝ) (h : 65/16*x ≤ 1) : x ≤ 16/65 := by linarith
theorem mode (x s : ℝ) (hx : 0<x) (hs : 0<s) :
    1/x * (x/(x+s))=1/(x+s) := by field_simp
theorem inverseEntry (a : ℝ) (h : D a ≠ 0) :
    (16/D a)/(16/189) = 189/D a := by field_simp; ring
theorem ladder (t : ℝ) :
    (t^2-8)^2-4*t^2=(t-4)*(t-2)*(t+2)*(t+4) := by ring
theorem bypass (x s : ℝ) : (x+s)^2-x^2=2*x*s+s^2 := by ring
theorem covGain (a b c p q : ℝ) :
    (p*q*c)^2*(a*b)=(p^2*a)*(q^2*b)*c^2 := by ring
theorem thermal (r t k : ℝ) (h : k ≠ 0) : (k*t)*(r/k)=t*r := by field_simp; ring
theorem relaxation (x a : ℝ) (h : 0<x) (k : 0<a) :
    x/(x+a)+a/(x+a)=1 := by rw [←add_div,div_self (by linarith)]
theorem work (a b c x y : ℝ) :
    a*x^2/2+b*y^2/2+c*x*y-(a*x^2/2+b*y^2/2)=c*x*y := by ring
theorem impostor (r : ℝ) : (r-1/3)-(r+1/3)= -2/3 := by ring
theorem inertia (r w : ℝ) : (r+w^2)-(r-w^2)=2*w^2 := by ring
theorem staticGap (r c : ℝ) : (r-c)-(r-c-1)=1 := by ring
theorem commutator (a b : ℝ) : (a+b)-(a-b)=2*b := by ring
theorem quad (a b : ℝ) : 4*a*b=(a+b)^2-(a-b)^2 := by ring
theorem fieldGain (k r n : ℝ) (h : k ≠ 0) : n/k^4*(k^4*r)=n*r := by field_simp; ring
theorem inverseClock (k t w : ℝ) (h : k ≠ 0) : w/k*(k*t)=w*t := by field_simp; ring
theorem separate (k t v : ℝ) : (k*t)*v=k*(t*v) := by ring
theorem stencil (z : ℝ) :
    2-(16*z-4*(2*z^2-1))/6=4*(1-z)^2/3 := by ring
theorem hidden (x p q : ℝ) : x*p-x*q=x*(p-q) := by ring
theorem hiddenVar (n : ℝ) : (2*n^2+n)-(n^2+n)=n^2 := by ring
theorem forceSlope (a b u v : ℝ) :
    (a*b+u*v)^2+(a*v-b*u)^2=(a^2+u^2)*(b^2+v^2) := by ring

-- Cleared denominators. The cut variable s is positive, z is below threshold.
theorem subtract1 (s z : ℝ) : s=(s-z)+z := by ring
theorem subtract2 (s z : ℝ) : s^2=(s+z)*(s-z)+z^2 := by ring
theorem subtract3 (s z : ℝ) : s^3=(s^2+s*z+z^2)*(s-z)+z^3 := by ring
theorem cancelContact (a b c x h : ℝ) :
    let F := fun y => a+b*y+c*y^2
    F (x+3*h)-3*F (x+2*h)+3*F (x+h)-F x=0 := by dsimp; ring
theorem divided (s x h : ℝ) :
    let a := s-x
    let b := s-x-h
    let c := s-x-2*h
    let d := s-x-3*h
    a*b*c-3*a*b*d+3*a*c*d-b*c*d=6*h^3 := by dsimp; ring
theorem positiveCut (s : Finset ℕ) (w x y : ℕ → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) :
    (∑ i ∈ s, w i*x i*y i)^2 ≤ (∑ i ∈ s, w i*(x i)^2)*(∑ i ∈ s, w i*(y i)^2) := by
  have h := sum_mul_sq_le_sq_mul_sq s (fun i => Real.sqrt (w i)*x i)
    (fun i => Real.sqrt (w i)*y i)
  have aux (f g : ℕ → ℝ) :
      ∑ i ∈ s, Real.sqrt (w i)*f i*(Real.sqrt (w i)*g i) = ∑ i ∈ s, w i*f i*g i := by
    apply sum_congr rfl
    intro i hi
    rw [show Real.sqrt (w i)*f i*(Real.sqrt (w i)*g i) =
      (Real.sqrt (w i))^2*f i*g i by ring, Real.sq_sqrt (hw i hi)]
  simp only [sq] at h ⊢
  rw [aux x y, aux x x, aux y y] at h
  simpa only [mul_assoc] using h

-- Realification. g is the real part of the Hermitian scalar product.
section
variable {E : Type} [AddCommGroup E] [Module ℝ E]
def Cut (A : E →ₗ[ℝ] E) : Prop :=
  ∀ x r, A (A x)=r • A x → r ≤ (0 : ℝ) → A x=0
theorem psdCut (g : E → E → ℝ) (A : E →ₗ[ℝ] E)
    (definite : ∀ x, g x x ≤ 0 → x=0)
    (lin : ∀ x (r : ℝ) y, g x (r • y)=r*g x y)
    (symm : ∀ x y, g (A x) y=g x (A y))
    (psd : ∀ x, 0 ≤ g x (A x)) : Cut A := by
  intro x r h hr
  apply definite
  rw [symm,h,lin]
  exact mul_nonpos_of_nonpos_of_nonneg hr (psd x)

theorem sj (W B : E →ₗ[ℝ] E) (p : Cut W) (q : Cut B)
    (wb : ∀ x, W (B x)=0) (bw : ∀ x, B (W x)=0)
    (v : E) (t : ℝ) (eig : W v-B v=t • v) :
    W v=(max t 0) • v := by
  rcases le_total t 0 with h|h
  · have e := congrArg W eig
    rw [map_sub,wb,sub_zero,map_smul] at e
    rw [p v t e h,max_eq_right h,zero_smul]
  · have e := congrArg B eig
    rw [map_sub,bw,zero_sub,map_smul] at e
    have f : B (B v)=(-t) • B v := by rw [neg_smul,←e,neg_neg]
    rw [q v (-t) f (by linarith),sub_zero] at eig
    rw [max_eq_left h,eig]

theorem sjUnique {ι : Type} (v : ι → E) (e : ι → ℝ)
    (span : ∀ A C : E →ₗ[ℝ] E, (∀ i, A (v i)=C (v i)) → A=C)
    (W B P : E →ₗ[ℝ] E) (p : Cut W) (q : Cut B)
    (wb : ∀ x, W (B x)=0) (bw : ∀ x, B (W x)=0)
    (h : ∀ i, W (v i)-B (v i)=e i • v i)
    (k : ∀ i, P (v i)=max (e i) 0 • v i) : W=P := by
  apply span
  intro i
  exact (sj W B p q wb bw _ _ (h i)).trans (k i).symm
end
theorem sjBuild (t : ℝ) :
    max t 0-max (-t) 0=t ∧ max t 0*max (-t) 0=0 := by
  rcases le_total t 0 with h|h
  · rw [max_eq_right h,max_eq_left (show 0 ≤ -t by linarith)]
    simp
  · rw [max_eq_left h,max_eq_right (show -t ≤ 0 by linarith)]
    simp
theorem sjScale (k t : ℝ) (h : 0 ≤ k) :
    max (k*t) 0=k*max t 0 := by
  rcases le_total t 0 with j|j
  · rw [max_eq_right (mul_nonpos_of_nonneg_of_nonpos h j),max_eq_right j,mul_zero]
  · rw [max_eq_left (mul_nonneg h j),max_eq_left j]

-- LAW-0375 strict convexity, given its analytic no-three-collinear and small-ratio lemmas.
def chord (V : ℝ → ℝ) (a b c : ℝ) :=
  (c-a)*V b - (c-b)*V a - (b-a)*V c
theorem convexFive (V : ℝ → ℝ) (c : ℝ)
    (hv : ContinuousOn V (Set.Icc 0 c)) (hz : V 0=0)
    (small : ∃ t, 0<t ∧ t<c ∧ c*V t<t*V c)
    (nc : ∀ x y, 0<x → x<y → y<c → chord V x y c ≠ 0)
    (a b : ℝ) (ha : 0<a) (hab : a<b) (hbc : b<c) :
    chord V a b c < 0 := by
  obtain ⟨t,ht,htc,hlt⟩ := small
  let X := fun z : ℝ => z*a
  let Y := fun z : ℝ => (1-z)*t+z*b
  have rel : ∀ z ∈ Set.Icc (0:ℝ) 1, 0 ≤ X z ∧ X z < Y z ∧ Y z < c := by
    rintro z ⟨hz0,hz1⟩
    dsimp [X,Y]
    refine ⟨mul_nonneg hz0 ha.le,?_,?_⟩
    · rcases hz0.eq_or_lt with h|h
      · subst z; simp [ht]
      nlinarith [mul_nonneg (sub_nonneg.mpr hz1) ht.le,mul_pos h (sub_pos.mpr hab)]
    · rcases hz0.eq_or_lt with h|h
      · subst z; simp [htc]
      nlinarith [mul_nonneg (sub_nonneg.mpr hz1) (sub_nonneg.mpr htc.le),mul_pos h (sub_pos.mpr hbc)]
  have cx : Continuous X := by unfold X; fun_prop
  have cy : Continuous Y := by unfold Y; fun_prop
  have vx : ContinuousOn (V ∘ X) (Set.Icc 0 1) :=
    hv.comp cx.continuousOn (by
      intro z h
      obtain ⟨p,q,r⟩ := rel z h
      exact ⟨p,(q.trans r).le⟩)
  have vy : ContinuousOn (V ∘ Y) (Set.Icc 0 1) :=
    hv.comp cy.continuousOn (by
      intro z h
      obtain ⟨p,q,r⟩ := rel z h
      exact ⟨p.trans q.le,r.le⟩)
  let F := fun z => chord V (X z) (Y z) c
  have f : ContinuousOn F (Set.Icc 0 1) :=
    (((continuousOn_const.sub cx.continuousOn).mul vy).sub
      ((continuousOn_const.sub cy.continuousOn).mul vx)).sub
      ((cy.continuousOn.sub cx.continuousOn).mul continuousOn_const)
  have zero : F 0 < 0 := by simp [F,X,Y,chord,hz]; linarith
  by_contra! bad
  have one : 0 ≤ F 1 := by simpa [F,X,Y] using bad
  obtain ⟨z,hz',eq⟩ := intermediate_value_Icc (show (0:ℝ) ≤ 1 by norm_num) f
    (show (0:ℝ) ∈ Set.Icc (F 0) (F 1) from ⟨zero.le,one⟩)
  have pos : 0<z := lt_of_le_of_ne hz'.1 (by intro e; subst z; exact (ne_of_lt zero) eq)
  exact nc (X z) (Y z) (mul_pos pos ha) (rel z hz').2.1 (rel z hz').2.2 eq
theorem released (a b h k : ℝ) :
    (a+h)*(b+k)-(a+h)*b-a*(b+k)+a*b=h*k := by ring
theorem falseLoad (a b t : ℝ) (ht : t ≠ 0) :
    (t*a+1)*(t*b+1)=t^2*((a+1/t)*(b+1/t)) := by field_simp; ring
theorem fourth (m v : ℝ) :
    (m^4+6*m^2*v+3*v^2)-3*(m^2+v)^2= -2*m^4 := by ring
end L376
#print axioms L376.stability
#print axioms L376.support
#print axioms L376.expandT
#print axioms L376.band
#print axioms L376.extrema
#print axioms L376.rationalMax
#print axioms L376.remBound
#print axioms L376.interp
#print axioms L376.moment
#print axioms L376.spectral3
#print axioms L376.exactShift
#print axioms L376.exactD
#print axioms L376.graphBound
#print axioms L376.mode
#print axioms L376.inverseEntry
#print axioms L376.ladder
#print axioms L376.bypass
#print axioms L376.covGain
#print axioms L376.thermal
#print axioms L376.relaxation
#print axioms L376.work
#print axioms L376.impostor
#print axioms L376.inertia
#print axioms L376.staticGap
#print axioms L376.commutator
#print axioms L376.quad
#print axioms L376.fieldGain
#print axioms L376.inverseClock
#print axioms L376.separate
#print axioms L376.stencil
#print axioms L376.hidden
#print axioms L376.hiddenVar
#print axioms L376.forceSlope
#print axioms L376.subtract1
#print axioms L376.subtract2
#print axioms L376.subtract3
#print axioms L376.cancelContact
#print axioms L376.divided
#print axioms L376.positiveCut
#print axioms L376.psdCut
#print axioms L376.sj
#print axioms L376.sjUnique
#print axioms L376.sjBuild
#print axioms L376.sjScale
#print axioms L376.convexFive
#print axioms L376.released
#print axioms L376.falseLoad
#print axioms L376.fourth
