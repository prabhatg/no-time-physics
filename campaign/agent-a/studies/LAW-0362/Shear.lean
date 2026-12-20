import Mathlib
noncomputable section
namespace W362

theorem helicity (x y a b : ℂ) :
 (x*a-y*b)+Complex.I*(x*b+y*a)=(x+Complex.I*y)*(a+Complex.I*b) := by
 linear_combination -y*b * Complex.I_sq

theorem tensorNorm (x y u v : ℝ) :
 (x*u-y*v)^2+(x*v+y*u)^2=(x^2+y^2)*(u^2+v^2) := by ring

theorem traceDrop (x y z : ℝ) : ((x+z)-(y+z))/2=(x-y)/2 := by ring

theorem improvements (x y a : ℝ) (hx : x=0) (hy : y=0) :
 a*(x^2-y^2)=0 ∧ a*x*y=0 := by simp [hx,hy]

theorem chargeScale (p j t q : ℝ) (h : 2*q*t=p*j) :
 4*q^2*t^2=p^2*j^2 := by
 calc
  _ = (2*q*t)^2 := by ring
  _ = _ := by rw [h]; ring

theorem dot (a b c d : ℝ) :
 (a*c+b*d)^2+(a*d-b*c)^2=(a^2+b^2)*(c^2+d^2) := by ring

theorem difference (u v a b g : ℝ) :
 ((u+g*a)^2+(v+g*b)^2)-((u-g*a)^2+(v-g*b)^2)=4*g*(u*a+v*b) := by ring

theorem bothPhases (x y a b c d : ℝ) :
 x*(a*c+b*d)+y*(a*d-b*c)=(x*a-y*b)*c+(x*b+y*a)*d := by ring

theorem residual (x y a b c d : ℝ) :
 (c^2+d^2)+(x^2+y^2)*(a^2+b^2)-2*(x*(a*c+b*d)+y*(a*d-b*c)) =
 (c-(x*a-y*b))^2+(d-(x*b+y*a))^2 := by ring

theorem nullIff (a b : ℝ) : a^2+b^2=0 ↔ a=0 ∧ b=0 := by
 constructor
 · intro h
   constructor <;> nlinarith [sq_nonneg a,sq_nonneg b]
 · rintro ⟨rfl,rfl⟩
   norm_num

theorem angular (x y r : ℝ) (h : x^2+y^2=r^2) :
 2*x^2-r^2=x^2-y^2 := by linarith

theorem balanced (k w x y : ℝ) :
 k*w*x^2+k*w*y^2=k*w*(x^2+y^2) := by ring

theorem pureRatio (a x y : ℝ) : (x*a)^2+(y*a)^2=(x^2+y^2)*a^2 := by ring

theorem weightedZero {ι : Type} [Fintype ι] (w r : ι → ℝ)
 (hw : ∀ i, 0 < w i) (hz : ∑ i, w i * (r i)^2 = 0) (i : ι) : r i = 0 := by
 have hh : w i * (r i)^2 ≤ ∑ j, w j * (r j)^2 :=
   Finset.single_le_sum (f := fun j => w j * (r j)^2)
    (fun j _ => mul_nonneg (hw j).le (sq_nonneg _)) (Finset.mem_univ i)
 rw [hz] at hh
 by_contra h
 exact (not_lt_of_ge hh) (mul_pos (hw i) (sq_pos_of_ne_zero h))

theorem coulomb (x : ℝ) : (1+x^2)-2*1+1=x^2 := by ring
theorem delay (x y u v : ℝ) (h : u^2+v^2=1) :
 (x*u-y*v)^2+(x*v+y*u)^2=x^2+y^2 := by rw [tensorNorm,h,mul_one]

theorem ambiguity (s t a : ℝ) :
 (1+a*s*(s-t))-1=a*s*(s-t) := by ring
theorem anchor (a t : ℝ) : 1+a*t*(t-t)=1 ∧ 1+a*0*(0-t)=1 := by simp

def diff (f : ℝ → ℝ) (x h : ℝ) : ℝ :=
 f (x+3*h)-3*f (x+2*h)+3*f (x+h)-f x

theorem dropContacts (x h a b c : ℝ) :
 diff (fun t => a+b*t+c*t^2) x h = 0 := by unfold diff; ring
theorem cubic (x h : ℝ) :
 diff (fun t => t^3) x h = 6*h^3 := by unfold diff; ring
theorem resolvent (x h s : ℝ)
 (h0 : s+x ≠ 0) (h1 : s+(x+h) ≠ 0)
 (h2 : s+(x+2*h) ≠ 0) (h3 : s+(x+3*h) ≠ 0) :
 diff (fun t => 1/(s+t)) x h =
 -6*h^3/((s+x)*(s+(x+h))*(s+(x+2*h))*(s+(x+3*h))) := by
 unfold diff
 field_simp
 ring

theorem tangent (t s m : ℝ) :
 (t+m)^2-(t+s)*(t+2*m-s)=(s-m)^2 := by ring

theorem upper (s b t : ℝ) :
 (s+t)*(s^2-(4+2*b+t)*s+(b^2+8*b+4*t+2*b*t+t^2))-(t+4)*(t+b)^2 =
 (s-4)*(s-b)^2 := by ring

theorem slopeFree (x y b : ℝ) : (x+b*y)-x=b*y := by ring

theorem ward (q p a : ℝ) : q*(p*a)-p*(q*a)=0 := by ring

theorem threshold (s m v : ℝ) (h : s*v^2=s-4*m^2) :
 3*s*v^3+8*m^2*v^3=s*v^3*(5-2*v^2) := by
 linear_combination 2*v^3*h

theorem thermal (x y : ℝ) : (1+x)*(1+y)-x*y=1+x+y ∧
 (1-x)*(1-y)-x*y=1-x-y := by constructor <;> ring

theorem doppler (x y : ℝ) : (x+y)*(x-y)=x^2-y^2 := by ring

theorem entropyCount : 3+2+9+4+1+1+1+1=(22 : ℕ) := by decide
end W362
#print axioms W362.helicity
#print axioms W362.tensorNorm
#print axioms W362.traceDrop
#print axioms W362.improvements
#print axioms W362.chargeScale
#print axioms W362.dot
#print axioms W362.difference
#print axioms W362.bothPhases
#print axioms W362.residual
#print axioms W362.nullIff
#print axioms W362.angular
#print axioms W362.balanced
#print axioms W362.pureRatio
#print axioms W362.weightedZero
#print axioms W362.coulomb
#print axioms W362.delay
#print axioms W362.ambiguity
#print axioms W362.anchor
#print axioms W362.dropContacts
#print axioms W362.cubic
#print axioms W362.resolvent
#print axioms W362.tangent
#print axioms W362.upper
#print axioms W362.slopeFree
#print axioms W362.ward
#print axioms W362.threshold
#print axioms W362.thermal
#print axioms W362.doppler
#print axioms W362.entropyCount

namespace W362

theorem curvatureLimit (b ξ : ℝ) (h : b ≠ 0) (eq : -(ξ*b) = -b/2) : ξ = 1/2 := by
 apply mul_right_cancel₀ h
 linarith

theorem scalarOrder : (1:ℝ)-6*(1/2) = -2 := by norm_num
theorem ordinary (n : ℝ) : 4*(-2)+45+n-4*12 = n-11 := by ring
theorem susy : (98:ℝ)*(-2)+61-4*12 = -183 := by norm_num
theorem needTwelve (n : ℤ) : 0 < n-11 ↔ 12 ≤ n := by omega
theorem ratio (a b : ℝ) (h : 40*a=48*b) : 6*b=5*a := by linarith
theorem negGravity (a b c : ℝ) (ha : 0 < a) (hb : b < 0) (hc : 0 < c) :
 a/(c*b)<0 := div_neg_of_pos_of_neg ha (mul_neg_of_pos_of_neg hc hb)

theorem intervalBox (t x : ℝ) (ht : 0 < t) (hx : 1 ≤ x) :
 min t (t*x) * min t (t/x) / (t*t) = 1/x := by
 have hp : 0 < x := by linarith
 have h1 : t ≤ t*x := by nlinarith
 have h2 : t/x ≤ t := by rw [div_le_iff₀ hp]; exact h1
 rw [min_eq_left h1,min_eq_right h2]
 field_simp
 ring

theorem rapidityTwo (t a : ℝ) (ht : 0 < t) (ha : 0 ≤ a) :
 min t (t*Real.exp a) * min t (t/Real.exp a) / (t*t) = Real.exp (-a) := by
 rw [intervalBox t (Real.exp a) ht (Real.one_le_exp_iff.mpr ha), Real.exp_neg, one_div]

theorem fourVolume (x : ℝ) (h : x ≠ 0) :
 96*((1/(2*x))^2/8-x*(1/(2*x))^3/6)=1/x^2 := by
 field_simp
 ring

theorem zeroSampling (p : ℝ) (n : ℕ) (h : p < 1) : 0 < (1-p)^n :=
 pow_pos (sub_pos.mpr h) n

theorem leakage (x y : ℝ) (hx : 0 < x) (hy : 0 < y) :
 -Real.log (x*y) = -Real.log x - Real.log y := by
 rw [Real.log_mul hx.ne' hy.ne']; ring

/-- Assign each certified open half-plane its central angle in quarter-turn units. -/
def delta (i j : ℤ) := (j-i+2)%4-2

def turns : List ℤ → ℤ
 | [] => 0
 | [_] => 0
 | i::j::rest => delta i j + turns (j::rest)

def lip : List ℤ := [0,1,2,3,0,1,2]
def inner : List ℤ := [2,1,0,3,2]
def lower : List ℤ := [2,3,0,1,2,3,0]
def outline : List ℤ := lip ++ inner ++ lower
def square : List ℤ := [1,2,3,0,1]

theorem lipTurn : turns lip = 6 := by decide
theorem contourTurn : turns outline = 8 := by decide
theorem boxTurn : turns square = 4 := by decide

/-- Adjacent lifts differ by less than a half turn, so the indicated lift is unique. -/
theorem liftUnique (i j a b : ℤ) (hi : a % 4 = i % 4) (hj : b % 4 = j % 4)
 (h : -2 < b-a) (k : b-a < 2) : b-a=delta i j := by
 unfold delta
 omega

theorem argumentCount (zeros poles : ℤ)
 (arg : 4*(zeros-poles)=turns outline) (hp : poles=0) : zeros = 2 := by
 rw [contourTurn] at arg
 omega

theorem isolate (n : ℤ) (arg : 4*n=turns square) : n = 1 := by
 rw [boxTurn] at arg
 omega

theorem noOthers (a b rest : ℕ) (h : a+b+rest=2)
 (ha : a≥1) (hb : b≥1) : rest=0 ∧ a=1 ∧ b=1 := by omega

theorem sheetNull (a b z : ℂ) (ha : a ≠ 0) (hb : z+3*b ≠ 0)
 (hz : z+b ≠ 0) : a^2*z^2*(z+3*b)/(z+b)^3=0 ↔ z=0 := by
 simp [div_eq_zero_iff,ha,hb,hz]

end W362
#print axioms W362.curvatureLimit
#print axioms W362.scalarOrder
#print axioms W362.ordinary
#print axioms W362.susy
#print axioms W362.needTwelve
#print axioms W362.ratio
#print axioms W362.negGravity
#print axioms W362.intervalBox
#print axioms W362.rapidityTwo
#print axioms W362.fourVolume
#print axioms W362.zeroSampling
#print axioms W362.leakage
#print axioms W362.lipTurn
#print axioms W362.contourTurn
#print axioms W362.boxTurn
#print axioms W362.liftUnique
#print axioms W362.argumentCount
#print axioms W362.isolate
#print axioms W362.noOthers
#print axioms W362.sheetNull
