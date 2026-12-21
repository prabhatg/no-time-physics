import Mathlib
noncomputable section
namespace L370
open Finset

theorem noSpacelike (a b : ℝ) (ha : a=0) (hb : b=0) :
    a+b=0 ∧ 2*a=0 := by simp [ha,hb]

theorem commonFuture (n : ℕ) (a b : ℝ) :
    ∑ _i ∈ range n, a*b = (n:ℝ)*a*b := by simp [mul_assoc]

theorem lowerTriangular {ι : Type} (s : Finset ι) (x y : ι)
    (rel : ι → ι → Prop) (tr : ∀ i j k, rel i j → rel j k → rel i k)
    (u v : ι → ι → ℝ) (hu : ∀ i j, ¬rel i j → u i j=0)
    (hv : ∀ i j, ¬rel i j → v i j=0) (h : ¬rel x y) :
    ∑ k ∈ s, u x k * v k y = 0 := by
  apply Finset.sum_eq_zero
  intro k _
  by_cases e : rel x k
  · rw [hv k y (fun a => h (tr x k y e a)), mul_zero]
  · rw [hu x k e, zero_mul]

theorem twoBranches (x y H : ℝ) :
    H*((x+y/2)^2-(x-y/2)^2)/2=y*H*x := by ring

theorem noiseFreedom (x y H R N : ℝ) :
    y*H*x+y*(R-H)*x+N*y^2=y*R*x+N*y^2 := by ring

theorem mellin (z : ℝ) :
    (z+2)*(z+3)*(z+4)*(z+6) -9*z*(z+3)*(z+4)*(z+6)
    +16*z*(z+2)*(z+4)*(z+6)-9*z*(z+2)*(z+3)*(z+6)
    +z*(z+2)*(z+3)*(z+4) = 144 := by ring

theorem divergence (u v z : ℝ) : u*(v*z)-v*(u*z)=0 := by ring

theorem localized {ι : Type} (s : Finset ι) (u : ι → ℝ)
    (v : ι → ι → ℝ) (der : ι → ι → ℝ)
    (h : ∀ j ∈ s, ∑ i ∈ s, der i j * v i j = 0) :
    ∑ j ∈ s, ∑ i ∈ s, u j * (der i j * v i j) = 0 := by
  apply Finset.sum_eq_zero
  intro j hj
  rw [← Finset.mul_sum, h j hj, mul_zero]

theorem inverse (f b c r s : ℝ) :
    c*(-f*r+(f-b)*s)+b*(b*r+(c-b)*s)=(b^2-f*c)*(r-s) ∧
    b*(-f*r+(f-b)*s)+f*(b*r+(c-b)*s)= -(b^2-f*c)*s := by
  constructor <;> ring

theorem slip (f b c : ℝ) : (b-f)^2-f*(f-2*b+c)=b^2-f*c := by ring

theorem rankOne (g s t r u : ℝ) :
    r*u+g*(r*t+s*u)+g^2*s*t=(r+g*s)*(u+g*t) := by ring

theorem rigidity (f b c : ℝ) (pos : 0 < f) (reg : 0 < b^2-f*c)
    (h : f*b=2*(b^2-f*c)) (k : f*(c-b)=b^2-f*c) :
    b=2*f ∧ c=3*f := by
  have hb : 0 < b := pos_of_mul_pos_right (by linarith : 0 < f*b) pos.le
  have hc : 2*c=3*b := by
    apply mul_left_cancel₀ pos.ne'
    linarith
  have q : b=2*f := by
    apply mul_left_cancel₀ hb.ne'
    nlinarith [congrArg (fun x : ℝ => f*x) hc]
  constructor <;> linarith

theorem pivot (A B C D E w : ℝ) :
    A-w^2*E/2+w*(D+2*w*E)+2*(B-w*E/2)+(C+E/2) =
    A+2*B+C+D+E-(1-w)^2*E/2-(1-w)*(D+2*w*E) := by ring

theorem weightGap (E w k : ℝ) (e : 0 ≤ E) : 0 ≤ E*(1-w-k)^2 :=
    mul_nonneg e (sq_nonneg _)

theorem returnPole (E w : ℝ) :
    w^2*E/2 + 2*(w*E/2)-E/2-2*w*E+E=(1-w)^2*E/2 := by ring

theorem obstruction (g h m k t : ℝ) (a : 0 ≤ h) (b : 0 ≤ m)
    (c : 0 ≤ k) (d : 0 ≤ t) (bad : g*m<h^2) :
    (g-t)*m < (h+k)^2 := by
  nlinarith [mul_nonneg d b, mul_nonneg a c, sq_nonneg k]

theorem pressureGap (x m D : ℝ) :
    (x/2-(x^2-2*m)/2+m)^2-(1/2+x+m+D+(x^2-2*m)/2)*m =
    (x^2-2*m)*(x-1)^2/4-(D+2*(x^2-2*m))*m := by ring

theorem jetGap (p : ℝ) :
    (2*(7*p^2-8*p+15))^2 - 6*(4*p^2-4*p-5)*((16*p^2-14*p+45)/2)
    =4*p^2*(p-11)^2+(12*p-105/4)^2+14175/16 := by ring

theorem strictGap (p : ℝ) :
    0 < (2*(7*p^2-8*p+15))^2 - 6*(4*p^2-4*p-5)*((16*p^2-14*p+45)/2) := by
  rw [jetGap]
  positivity

theorem positivePressureJet (p : ℝ) : 0 < 16*p^2-14*p+45 := by
  nlinarith [sq_nonneg (8*p-7/2)]

theorem positiveCrossJet (p : ℝ) : 0 < 7*p^2-8*p+15 := by
  nlinarith [sq_nonneg (7*p-4)]

theorem counterGate (x k : ℝ) : x + k - x = k := by ring

theorem closedEnergy (x heat read : ℝ) : x-read-heat+read+heat=x := by ring

theorem memory (x : ℝ) : (2+x^2)/3-((2+x)/3)^2=2*(1-x)^2/9 := by ring
end L370
#print axioms L370.noSpacelike
#print axioms L370.commonFuture
#print axioms L370.lowerTriangular
#print axioms L370.twoBranches
#print axioms L370.noiseFreedom
#print axioms L370.mellin
#print axioms L370.divergence
#print axioms L370.localized
#print axioms L370.inverse
#print axioms L370.slip
#print axioms L370.rankOne
#print axioms L370.rigidity
#print axioms L370.pivot
#print axioms L370.weightGap
#print axioms L370.returnPole
#print axioms L370.obstruction
#print axioms L370.pressureGap
#print axioms L370.jetGap
#print axioms L370.strictGap
#print axioms L370.positivePressureJet
#print axioms L370.positiveCrossJet
#print axioms L370.counterGate
#print axioms L370.closedEnergy
#print axioms L370.memory
