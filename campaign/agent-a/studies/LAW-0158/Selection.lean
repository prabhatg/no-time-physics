import Std
namespace Selection
set_option maxHeartbeats 2000000

theorem zeroAtiyah {T E H : Type} [Zero H] (π : E → T) (δ : T → H)
    (exactness : ∀ e, δ (π e) = 0) (lift : ∀ t, ∃ e, π e = t) :
    ∀ t, δ t = 0 := by
  intro t
  obtain ⟨e,rfl⟩ := lift t
  exact exactness e

theorem tangent (b c u v : Nat)
    (maps : b + 28 = 126) (shapes : c+17=100)
    (inv : u+4=14) (invShape : v+1=12) :
    b=98 ∧ c=83 ∧ u=10 ∧ v=11 ∧ u+v-2=19 := by omega

theorem weak (rank ker cok : Nat) (left : rank+ker=53)
    (right : rank+cok=40) (minor : rank≥39) :
    (rank=39 ∧ cok=1 ∧ ker=14) ∨ (rank=40 ∧ cok=0 ∧ ker=13) := by omega

theorem jumpCriterion {B : Type} (image newImage : B → Prop) (u : B)
    (added : newImage u) (closed : image u → ∀ b, newImage b → image b)
    (incl : ∀ b, image b → newImage b) :
    (∀ b, newImage b ↔ image b) ↔ image u := by
  constructor
  · intro h
    exact (h u).mp added
  · intro h b
    exact ⟨closed h b, incl b⟩

theorem shear (c d : Int) :
    (∃ t, c+t=0 ∧ d+t=0) ↔ c-d=0 := by
  constructor
  · rintro ⟨t,h,k⟩
    omega
  · intro h
    exact ⟨-c, by omega, by omega⟩
theorem invariant (c d t : Int) : (c+t)-(d+t)=c-d := by omega
theorem independent (r s : Int)
    (c2 : -770160537941*r=0) (c1 : -167660775508*r+s=0) :
    r=0 ∧ s=0 := by omega
def slope (c d p : Int) : Int :=
  -770160537941*c + 258476980338*d + 450399*p
theorem compensate (k : Int) : slope (450399*k) 0 (770160537941*k)=0 := by
  unfold slope
  omega
theorem transverse (k : Int) : slope 0 (150133*k) (-86158993446*k)=0 := by
  unfold slope
  omega
theorem frozenMap (p : Int) : slope 0 0 p=0 ↔ p=0 := by
  unfold slope
  omega
theorem frozenShape (c : Int) : slope c 0 0=0 ↔ c=0 := by
  unfold slope
  omega

theorem hiddenCannotSelect {P F : Type} (H : P → Prop) (T : P → F → Prop)
    (p : P) (h : H p) (bad : ∃ f, ¬ T p f) : ¬ (∀ x f, H x → T x f) := by
  obtain ⟨f,k⟩ := bad
  exact fun force => k (force p f h)

theorem minorCriterion {K : Type} [Zero K] [Mul K]
    (cancel : ∀ x y : K, x*y=0 → x=0 ∨ y=0) (z : ∀ x : K, 0*x=0)
    (t u : K) (nz : u≠0) : t*(t*(t*u))=0 ↔ t=0 := by
  constructor
  · intro h
    by_cases e : t=0
    · exact e
    · exact (cancel _ _ ((cancel _ _ ((cancel _ _ h).resolve_left e)).resolve_left e)).resolve_right nz
  · intro h
    rw [h,z]
theorem descending (a b : Int) (pa : 0<a) (pb : 0<b)
    (small : a≤3 ∧ b≤3) (budget : a+b≤4)
    (desc : (a+b)%3=0) : (a=1 ∧ b=2) ∨ (a=2 ∧ b=1) := by omega
theorem chargedPair (x y : Int) (xp : x≥0) (yp : y≥0)
    (flat : x+y=0) : x=0 ∧ y=0 := by omega
theorem anomaly (q r h k : Int) :
    2*(4*q-6*r)-3*(4*q+h+k-10*r)+(2*q+3*h-6*r)+(2*q+3*k-6*r)=6*r := by omega
theorem dressing (a b x y m h k w : Int) :
    a+b+x+y-m-w=(a+h+x-w)+(b+k+y-w)-(h+k+m-w) := by omega
theorem mass (a b d : Int) (h : 2*a+b=0) (k : 3*b+d=0) : 6*a=d := by omega
theorem census : 24*9*2=432 ∧ 6*27*2=324 := by decide +kernel
#print axioms zeroAtiyah
#print axioms tangent
#print axioms weak
#print axioms jumpCriterion
#print axioms shear
#print axioms invariant
#print axioms independent
#print axioms compensate
#print axioms transverse
#print axioms frozenMap
#print axioms frozenShape
#print axioms hiddenCannotSelect
#print axioms minorCriterion
#print axioms descending
#print axioms chargedPair
#print axioms anomaly
#print axioms dressing
#print axioms mass
#print axioms census
end Selection
