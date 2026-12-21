import Mathlib
noncomputable section
namespace L379

def Ident {P Y Z : Type} (law : P → Y) (target : P → Z) : Prop :=
  ∀ x y, law x = law y → target x = target y

theorem factor {P Y Z : Type} (law : P → Y) (f : Y → Z) :
    Ident law (fun x => f (law x)) := by
  intro x y h
  exact congrArg f h

theorem obstruction {P Y Z : Type} {law : P → Y} {f : P → Z} {x y : P}
    (h : law x = law y) (d : f x ≠ f y) : ¬ Ident law f := fun a => d (a x y h)

theorem common {P Y Z : Type} {a b : P → Y} {f : P → Z}
    (h : Ident a f) : Ident (fun x => (a x,b x)) f := by
  intro x y he
  exact h x y (congrArg Prod.fst he)

theorem quotient {P Y Z : Type} [Nonempty Z] {law : P → Y} {f : P → Z} :
    Ident law f ↔ ∃ g : Y → Z, ∀ x, f x = g (law x) := by
  classical
  constructor
  · intro h
    let g : Y → Z := fun y => if w : ∃ x, law x = y then f w.choose else Classical.arbitrary Z
    refine ⟨g, fun x => ?_⟩
    have ex : ∃ a, law a = law x := ⟨x,rfl⟩
    simp only [g, dif_pos ex]
    exact h x ex.choose ex.choose_spec.symm
  · rintro ⟨g,h⟩ x y hxy
    rw [h x, h y, hxy]

theorem kernel {V W Y : Type} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]
    (A : V →ₗ[ℝ] W) (f : V →ₗ[ℝ] ℝ) {K : W → Y} (hi : Function.Injective K) :
    Ident (fun x => K (A x)) f ↔ ∀ v, A v = 0 → f v = 0 := by
  constructor
  · intro h v hv
    simpa using h v 0 (by dsimp; rw [hv, map_zero])
  · intro h x y he
    have e := hi he
    have z := h (x-y) (by rw [map_sub,e,sub_self])
    exact sub_eq_zero.mp (by simpa using z)

theorem post {P Y Z R : Type} (ch : Y → R) {law : P → Y} {f : P → Z}
    (n : ¬Ident law f) : ¬Ident (fun x => ch (law x)) f := by
  intro h
  exact n (fun x y he => h x y (congrArg ch he))

theorem overlap {P Q Y : Type} (a : P → Y) (b : Q → Y) (f : P → ℝ) (g : Q → ℝ) :
    Ident (Sum.elim a b) (Sum.elim f g) ↔
    Ident a f ∧ Ident b g ∧ ∀ x y, a x = b y → f x = g y := by
  constructor
  · intro h
    exact ⟨fun x y => h (.inl x) (.inl y), fun x y => h (.inr x) (.inr y),
      fun x y => h (.inl x) (.inr y)⟩
  · rintro ⟨ha,hb,h⟩ (x|x) (y|y) e
    · exact ha x y e
    · exact h x y e
    · exact (h y x e.symm).symm
    · exact hb x y e

-- Real log-coordinates except the signed vacuum split. Each field is free.
structure Model where
  L : ℝ
  T : ℝ
  M : ℝ
  speed : ℝ
  action : ℝ
  grav : ℝ
  density : ℝ
  signal : ℝ
  offset : ℝ
  charge : ℕ → ℝ
  detector : ℕ → ℝ
  dark : ℝ
  tracer : ℝ
  staticTerm : ℝ
  support : ℝ

def read (x : Model) :=
 (x.density+4*x.L, x.speed+x.T-x.L, x.action+x.T-x.M-2*x.L,
  x.grav+x.M+2*x.T-3*x.L, x.signal+x.offset,
  (fun i => x.charge i+x.detector i), x.dark+x.tracer, x.staticTerm+x.support)

def units (x : Model) (l t m : ℝ) : Model :=
 {x with L:=x.L+l, T:=x.T+t, M:=x.M+m, speed:=x.speed+l-t, action:=x.action+m+2*l-t, grav:=x.grav+3*l-m-2*t, density:=x.density-4*l}

theorem invariant (x : Model) (l t m : ℝ) : read (units x l t m) = read x := by
  simp only [read, units, Prod.mk.injEq]
  repeat' apply And.intro
  all_goals first | rfl | ring

-- A single explicit admissible starting world.
def ref : Model := ⟨0,0,0,0,0,0,0,0,0,fun _ => 0,fun _ => 0,0,0,0,0⟩
theorem noLength : ¬Ident read Model.L :=
  obstruction (invariant ref 1 0 0) (by norm_num [units,ref])
theorem noTime : ¬Ident read Model.T :=
  obstruction (invariant ref 0 1 0) (by norm_num [units,ref])
theorem noSpeed : ¬Ident read Model.speed :=
  obstruction (invariant ref 1 0 0) (by norm_num [units,ref])
theorem noAction : ¬Ident read Model.action :=
  obstruction (invariant ref 0 0 1) (by norm_num [units,ref])
theorem noG : ¬Ident read Model.grav :=
  obstruction (invariant ref 0 0 1) (by norm_num [units,ref])
def cosm (x : Model) := (x.signal+x.offset)*Real.exp (-2*x.L)
theorem noLambda : ¬Ident read cosm := by
  let p := {ref with offset := 1}
  apply obstruction (invariant p 1 0 0)
  norm_num [cosm,units,p,ref]

theorem noOffset : ¬Ident read Model.offset := by
  let p := {ref with offset := 1, signal := -1}
  exact obstruction (x:=p) (y:=ref) (by norm_num [read,p,ref]) (by norm_num [p,ref])

theorem noDark : ¬Ident read Model.dark := by
  let p := {ref with dark := 1, tracer := -1}
  exact obstruction (x:=p) (y:=ref) (by norm_num [read,p,ref]) (by norm_num [p,ref])

theorem noStatic : ¬Ident read Model.staticTerm := by
  let p := {ref with staticTerm := 1,support := -1}
  exact obstruction (x:=p) (y:=ref) (by norm_num [read,p,ref]) (by norm_num [p,ref])

def shift (x : Model) (d : ℕ → ℝ) : Model :=
 {x with charge:=fun i => x.charge i+d i, detector:=fun i => x.detector i-d i}
theorem matter (x : Model) (d : ℕ → ℝ) : read (shift x d) = read x := by
  have e : (fun i => x.charge i + d i + (x.detector i - d i)) =
      (fun i => x.charge i + x.detector i) := by funext i; ring
  simp only [read, shift, e]
theorem noCoupling (i : ℕ) : ¬Ident read (fun x => x.charge i) :=
  obstruction (matter ref (fun j => if j=i then 1 else 0)) (by norm_num [shift,ref])
theorem identifiedGravity :
    Ident read (fun x => x.grav+2*x.M-x.action-x.speed) := by
  intro x y h
  have e : x.grav+x.M+2*x.T-3*x.L = y.grav+y.M+2*y.T-3*y.L := congrArg (fun z => z.2.2.2.1) h
  have a : x.action+x.T-x.M-2*x.L = y.action+y.T-y.M-2*y.L := congrArg (fun z => z.2.2.1) h
  have c : x.speed+x.T-x.L = y.speed+y.T-y.L := congrArg (fun z => z.2.1) h
  dsimp
  linarith
theorem identifiedVac : Ident read (fun x => x.signal+x.offset) := by
  intro x y h
  exact congrArg (fun z => z.2.2.2.2.1) h

theorem poissonCell (d v k : ℝ) (h : k ≠ 0) : d/k^4 * (k^4*v) = d*v := by
  field_simp; ring
theorem homogeneous (a b r : ℝ) (hr : r ≠ 0) : (r*a)/(r*b)=a/b := by
  simp [mul_div_mul_left _ _ hr]
theorem powers (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (h : a^4=b^4) : a=b := by
  have hh : (a^2)^2=(b^2)^2 := by nlinarith
  have h2 : a^2=b^2 := by nlinarith [sq_nonneg a,sq_nonneg b]
  nlinarith
theorem twoPaths (a b c d : ℝ) (h : a+b=c+d) (g : a-b=c-d) :
    a=c ∧ b=d := by constructor <;> linarith
theorem thinning (a b : ℝ) (ha : 0<a) (hb : 0<b)
    (e : a/(1+a)=b/(1+b)) : a=b := by
  have h := (div_eq_div_iff (by linarith : 1+a≠0) (by linarith : 1+b≠0)).mp e
  nlinarith

theorem contrast (a b c : ℝ) (ha : a≠0) (hb : b≠0) :
    (a*c)/(a*b)=c/b := by field_simp; ring
theorem rankOne (a b c d : ℝ) : (a*b)*(c*d)=(a*d)*(c*b) := by ring
theorem composition (q x y : ℝ) : (q*x*x)*(q*y*y)=(q*x*y)^2 := by ring
theorem slope (a b c x y z : ℝ) (h : x≠y) (j : y≠z) :
  ((a+b*z+c)-(a+b*y+c))/(z-y) - ((a+b*y+c)-(a+b*x+c))/(y-x)=0 := by
  have h1 : z-y ≠ 0 := sub_ne_zero.mpr j.symm
  have h2 : y-x ≠ 0 := sub_ne_zero.mpr h.symm
  field_simp
  ring
theorem twoRange (w v u t f g : ℝ) :
    (w+v)*(w*u*f+v*t*g)-(w*u+v*t)*(w*f+v*g)=w*v*(u-t)*(f-g) := by ring

open Finset
theorem five {ι : Type} (s : Finset ι) (w u v : ι → ℝ) (a d m : ℝ)
    (pos : ∀ i ∈ s, 0 ≤ w i)
    (support : ∀ i ∈ s, d + m*(u i-a) ≤ v i)
    (cent : ∑ i ∈ s, w i*(u i-a) = 0) :
    d * (∑ i ∈ s, w i) ≤ ∑ i ∈ s, w i*v i := by
  have he := sum_le_sum (s:=s) (fun i hi => mul_le_mul_of_nonneg_left (support i hi) (pos i hi))
  calc
    _ = ∑ i ∈ s, w i*(d+m*(u i-a)) := by
      simp_rw [mul_add, ← mul_assoc, mul_comm (w _) m, mul_assoc m]
      rw [sum_add_distrib, ← mul_sum, cent, ← sum_mul]
      ring
    _ ≤ _ := he
theorem oneExit (k T m R G N h c : ℝ) (hm : m ≠ 0) (hr : R ≠ 0) :
  (k*(G*N*m/R^2)*T^2)*(k*R)^2*h*c =
    2*(h*k^2*T/(2*m))*(c*k*T)*N*(G*m^2) := by field_simp; ring
theorem matched (x b : ℝ) : (x+b)+(x-b)=2*x := by ring
theorem blind (x b k : ℝ) : x+k+(b-k)=x+b := by ring
theorem hidden (q z k : ℝ) : (q+k)+(z-k)=q+z := by ring
theorem census (x y l : ℝ) : (x+l)+(y-l)=x+y := by ring
theorem family (a b d : ℝ) : (a+d)-(b+d)=a-b := by ring
theorem growth (x gain : ℝ) : gain*(x-x)=0 := by ring
theorem polynomial (z a b c : ℝ) : (a+b*z+c*z^2)-(a+c*z^2)=b*z := by ring
theorem cyclic (x y z : ℝ) :
  ((x-y)^4-(x-y)^2*(x+y-2*z)^2)+((y-z)^4-(y-z)^2*(y+z-2*x)^2)+
    ((z-x)^4-(z-x)^2*(z+x-2*y)^2)=0 := by ring

-- Stability, compensating momentum and the passive completion.
theorem current (dx q ω : ℝ) (h : ω≠0) : ω*(-dx*q/ω) = -dx*q := by field_simp; ring
theorem pairWork (E x : ℝ) (h : x≠0) : (E/x-E*x)*x=E*(1-x^2) := by field_simp; ring
theorem cubic (s b a k : ℝ) : (s+1)*(s^2+b*k^2)+a*k^2 =
   s^3+s^2+b*k^2*s+(b+a)*k^2 := by ring
theorem hurwitz (b a k : ℝ) (hk : 0 < k) :
   (0 < (b+a)*k^2 ∧ (b+a)*k^2 < b*k^2) ↔ -b<a ∧ a<0 := by
  rw [mul_pos_iff_of_pos_right (by positivity : 0<k^2),
      mul_lt_mul_iff_of_pos_right (by positivity : 0<k^2)]
  constructor <;> rintro ⟨h,j⟩ <;> constructor <;> linarith
theorem cold (a : ℝ) (p : 0 ≤ a) (n : a ≤ 0) : a=0 := le_antisymm n p
theorem reciprocal (A t h r c d : ℝ) (p : A = -r*c*h) (q : 1 = -r*d*t) :
    c*h=A*t*d := by
  calc
    _ = (-r*d*t)*(c*h) := by rw [← q,one_mul]
    _ = _ := by rw [p]; ring
theorem equalPort (A t h d : ℝ) (hd : d≠0) (e : d*h=A*t*d) : h=A*t := by
  apply mul_right_cancel₀ hd
  linarith
theorem determinant (B g u : ℝ) :
    (B+(1+g)^2*u)*(1+u)-(g+(1+g)*u)^2 =
    (B-g^2)+u*(1+(B-g^2)) := by ring
theorem thermo (g q : ℝ) : (1+(g-(1+g)*q))=(1+g)*(1-q) := by ring
theorem loss (x : ℝ) : 1+x^2-2*x=(x-1)^2 := by ring
theorem single (x : ℝ) : (1-x^2)^2+(2*x)^2=(1+x^2)^2 := by ring
theorem settle (q x : ℝ) : q*(1-x)+q*x=q := by ring
theorem aliasing (p r a : ℝ) : (p+r)*a-p*a=r*a := by ring
theorem oneMore {P Y : Type} {obs : P → Y} {f q : P → ℝ}
    (bad : ¬Ident obs f) (r : ℝ)
    (align : ∀ x y, obs x = obs y → q x - q y = r * (f x - f y)) :
    Ident (fun x => (obs x,q x)) f ↔ r ≠ 0 := by
  constructor
  · intro h e
    apply bad
    intro x y he
    have g := align x y he
    rw [e,zero_mul] at g
    exact h x y (Prod.ext he (sub_eq_zero.mp g))
  · intro hr x y hh
    have he : obs x = obs y := congrArg Prod.fst hh
    have eq : q x = q y := congrArg Prod.snd hh
    have g := align x y he
    rw [eq,sub_self] at g
    exact sub_eq_zero.mp ((mul_eq_zero.mp g.symm).resolve_left hr)

theorem twoReaders (d e t u x y : ℝ) (hd : d≠0) (he : e≠0)
    (h : d*t=e*u) (j : d*x=e*y) : t/x=u/y := by
  calc
    t/x = (d*t)/(d*x) := (homogeneous t x d hd).symm
    _ = (e*u)/(e*y) := by rw [h,j]
    _ = u/y := homogeneous u y e he

theorem pin (a b h k : ℝ) (h1 : k ≠ 0)
    (q : a/h=b/k) (e : h=k) : a=b := by
  rw [e] at q
  exact (div_left_inj' h1).mp q
theorem genuine (x y z : ℝ) (h : x≠0) (e : x*y=x*z) : y=z := mul_left_cancel₀ h e
theorem markGain (r q b : ℝ) (h : b≠0) : r*b*(q/b)=r*q := by field_simp <;> ring
theorem transfer (h m c g u : ℝ) (hh : h≠0) (hc : c≠0) (hu : u≠0) :
    (g/u)*(m*u)^2/((h*u)*c)=g*m^2/(h*c) := by field_simp <;> ring
end L379
#print axioms L379.factor
#print axioms L379.obstruction
#print axioms L379.common
#print axioms L379.quotient
#print axioms L379.kernel
#print axioms L379.post
#print axioms L379.overlap
#print axioms L379.invariant
#print axioms L379.noLength
#print axioms L379.noTime
#print axioms L379.noSpeed
#print axioms L379.noAction
#print axioms L379.noG
#print axioms L379.noLambda
#print axioms L379.noOffset
#print axioms L379.noDark
#print axioms L379.noStatic
#print axioms L379.matter
#print axioms L379.noCoupling
#print axioms L379.identifiedGravity
#print axioms L379.identifiedVac
#print axioms L379.poissonCell
#print axioms L379.homogeneous
#print axioms L379.powers
#print axioms L379.twoPaths
#print axioms L379.thinning
#print axioms L379.contrast
#print axioms L379.rankOne
#print axioms L379.composition
#print axioms L379.slope
#print axioms L379.twoRange
#print axioms L379.five
#print axioms L379.oneExit
#print axioms L379.matched
#print axioms L379.blind
#print axioms L379.hidden
#print axioms L379.census
#print axioms L379.family
#print axioms L379.growth
#print axioms L379.polynomial
#print axioms L379.cyclic
#print axioms L379.current
#print axioms L379.pairWork
#print axioms L379.cubic
#print axioms L379.hurwitz
#print axioms L379.cold
#print axioms L379.reciprocal
#print axioms L379.equalPort
#print axioms L379.determinant
#print axioms L379.thermo
#print axioms L379.loss
#print axioms L379.single
#print axioms L379.settle
#print axioms L379.aliasing
#print axioms L379.oneMore
#print axioms L379.twoReaders
#print axioms L379.pin
#print axioms L379.genuine
#print axioms L379.markGain
#print axioms L379.transfer
