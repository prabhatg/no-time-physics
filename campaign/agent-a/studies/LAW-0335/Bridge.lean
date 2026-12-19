import Mathlib.Algebra.BigOperators.Ring.Finset
-- Exchange is the unchanged algebra from LAW-0334/Filter.lean.
import Mathlib.Tactic.NormNum
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

import Mathlib.Tactic.Positivity
import Mathlib.Data.List.Basic

namespace Exchange
noncomputable section
def f (b x : ℝ) := x/(x+b)
def sweep (p : ℝ) (F : ℝ → ℝ) (x : ℝ) := (p*F x-x*F p)/(p-x)
def project : List ℝ → (ℝ → ℝ) → ℝ → ℝ
| [], F => F
| p::ps, F => sweep p (project ps F)
def factor (b : ℝ) : List ℝ → ℝ
| [] => 1
| p::ps => f b p * factor b ps

theorem single (b x p : ℝ) (hb : 0≤b) (hx : 0<x) (hp : 0<p) (he : p ≠ x) :
    sweep p (f b) x = f b p * f b x := by
  unfold sweep f
  have h := sub_ne_zero.mpr he
  field_simp
  ring

theorem many (b : ℝ) (hb : 0≤b) (ps : List ℝ) (hd : ps.Nodup)
    (hp : ∀ p ∈ ps, 0<p) (x : ℝ) (hx : 0<x) (he : x ∉ ps) :
    project ps (f b) x = factor b ps * f b x := by
  induction ps generalizing x with
  | nil => simp [project,factor]
  | cons p ps ih =>
    simp only [List.nodup_cons] at hd
    have hp0 := hp p (by simp)
    have hp1 : ∀ z ∈ ps, 0<z := fun z hz => hp z (by simp [hz])
    have he0 : p ≠ x := by intro h; apply he; simp [h]
    have he1 : x ∉ ps := by intro h; apply he; simp [h]
    rw [project, factor]
    unfold sweep
    rw [ih hd.2 hp1 x hx he1, ih hd.2 hp1 p hp0 hd.1]
    have H := single b x p hb hx hp0 he0
    unfold sweep at H
    calc
      _ = factor b ps * ((p*f b x-x*f b p)/(p-x)) := by ring
      _ = _ := by rw [H]; ring

theorem nonnegative (b : ℝ) (hb : 0≤b) (ps : List ℝ) (hp : ∀ p ∈ ps, 0<p) :
    0 ≤ factor b ps := by
  induction ps with
  | nil => simp [factor]
  | cons p ps ih =>
    rw [factor]
    exact mul_nonneg (by have := hp p (by simp); unfold f; positivity)
      (ih fun z hz => hp z (by simp [hz]))

theorem shrink (b x y : ℝ) (hb : 0≤b) (hx : 0<x) (hy : 0≤y) :
    f b x*y ≤ y := by
  have h : f b x ≤ 1 := by unfold f; exact (div_le_one (by positivity)).mpr (by linarith)
  simpa using mul_le_mul_of_nonneg_right h hy

theorem linear (ps : List ℝ) (F G : ℝ → ℝ) (c x : ℝ) :
    project ps (fun y => c*F y + G y) x = c * project ps F x + project ps G x := by
  induction ps generalizing x with
  | nil => rfl
  | cons p ps ih =>
    simp only [project,sweep,ih]
    ring

theorem preserve (a p x : ℝ) (he : p ≠ x) :
    sweep p (fun _ => a) x = a := by
  unfold sweep
  apply (div_eq_iff (sub_ne_zero.mpr he)).mpr
  ring

theorem firstContact (c d p x : ℝ) (he : p ≠ x) :
    sweep p (fun y => c*y+d*y^2) x = -d*p*x := by
  unfold sweep
  apply (div_eq_iff (sub_ne_zero.mpr he)).mpr
  ring

theorem contact (c d p q x : ℝ) (h1 : p ≠ x) (h2 : p ≠ q) :
    project [q,p] (fun y => c*y+d*y^2) x = 0 := by
  simp only [project]
  unfold sweep
  have H := firstContact c d p x h1
  have K := firstContact c d p q h2
  unfold sweep at H K
  rw [H,K]
  ring

variable (a y z u v g h ε : ℝ)
theorem conserved :
    a*(2*u-v)+y*(3*u/2-v/2)+z*v =
      2*(a+3*y/4)*u+(a+y+z-2*(a+3*y/4))*v := by ring
theorem rank (t : ℝ) :
    (a+3*t)+(y-4*t)+(z+t)=a+y+z ∧ a+3*t+3*(y-4*t)/4=a+3*y/4 := by constructor <;> ring

theorem enclosure (hy : 0≤y) (hz : 0≤z) (hg : a+y+z ≤ g+ε)
    (hh : h-ε ≤ a+3*y/4) (hk : a+3*y/4 ≤ h+ε) :
    4*h-3*g-7*ε ≤ a ∧ a ≤ h+ε := by constructor <;> linarith
theorem width (hy : 0≤y) (hz : 0≤z) :
    0 ≤ (a+3*y/4) - (4*(a+3*y/4)-3*(a+y+z)) := by linarith

theorem gap (hh : 4*h>3*g) (hz : 0≤z)
    (e1 : g=a+y+z) (e2 : h=a+3*y/4) : 0<a := by linarith

def response : List (ℝ × ℝ) → ℝ → ℝ
| [] => fun _ => 0
| r::rs => fun x => r.1 * f r.2 x + response rs x

theorem zeroResponse (ps : List ℝ) (x : ℝ) :
    project ps (fun _ => 0) x = 0 := by
  induction ps generalizing x with
  | nil => rfl
  | cons p ps ih => simp [project,sweep,ih]

theorem spectrum (rs : List (ℝ × ℝ)) (hr : ∀ r ∈ rs, 0 ≤ r.1 ∧ 0 ≤ r.2)
    (ps : List ℝ) (hd : ps.Nodup) (hp : ∀ p ∈ ps, 0<p) (x : ℝ) (hx : 0<x)
    (he : x ∉ ps) : 0 ≤ project ps (response rs) x := by
  induction rs with
  | nil => rw [response, zeroResponse]
  | cons r rs ih =>
    obtain ⟨hw,hb⟩ := hr r (by simp)
    rw [response,linear,many _ hb ps hd hp x hx he]
    have H := nonnegative _ hb ps hp
    have K := ih (fun z hz => hr z (by simp [hz]))
    unfold f
    positivity

theorem hidden (p x : ℝ) (hp : p ≠ 0) (hx : p=x) : 1-(1-x/p)=1 := by
  rw [← hx,div_self hp]; ring
end
end Exchange

namespace Bridge
open Exchange
noncomputable section
-- Integration axioms restricted to the span of the positive-node kernels.
-- They hold for any finite positive measure on the nonnegative half-line.
inductive Span : (ℝ → ℝ) → Prop
  | atom (x : ℝ) (h : 0<x) : Span (fun b => f b x)
  | step (u v : ℝ → ℝ) (a b c : ℝ) (hu : Span u) (hv : Span v) :
      Span (fun s => (a*u s-b*v s)/c)
structure Integral where
  I : (ℝ → ℝ) → ℝ
  step : ∀ (u v : ℝ → ℝ) (a b c : ℝ), Span u → Span v →
    I (fun s => (a*u s-b*v s)/c) = (a*I u-b*I v)/c
  pos : ∀ u, Span u → (∀ s : ℝ, 0 ≤ s → 0 ≤ u s) → 0 ≤ I u

theorem pass (m : Integral) (ps : List ℝ) (hp : ∀ p ∈ ps, 0<p) (x : ℝ) (hx : 0<x) :
    Span (fun b => project ps (f b) x) ∧
    project ps (fun y => m.I (fun b => f b y)) x = m.I (fun b => project ps (f b) x) := by
  induction ps generalizing x with
  | nil => exact ⟨Span.atom x hx,rfl⟩
  | cons p ps ih =>
    have tail : ∀ z ∈ ps, 0<z := fun z hz => hp z (by simp [hz])
    obtain ⟨u,e⟩ := ih tail x hx
    obtain ⟨v,g⟩ := ih tail p (hp p (by simp))
    refine ⟨Span.step _ _ p x (p-x) u v, ?_⟩
    simp only [project,sweep,e,g]
    exact (m.step _ _ p x (p-x) u v).symm

theorem measure (m : Integral) (ps : List ℝ) (hd : ps.Nodup) (hp : ∀ p ∈ ps, 0<p)
    (x : ℝ) (hx : 0<x) (he : x ∉ ps) :
    0 ≤ project ps (fun y => m.I (fun b => f b y)) x := by
  obtain ⟨h,e⟩ := pass m ps hp x hx
  rw [e]
  apply m.pos _ h
  intro b hb
  rw [many b hb ps hd hp x hx he]
  exact mul_nonneg (nonnegative b hb ps hp) (div_nonneg hx.le (add_nonneg hx.le hb))

theorem wwRule (covariant conserved spinTwo massless carries : Prop)
    (WW : covariant → conserved → spinTwo → massless → ¬ carries)
    (s : spinTwo) (m : massless) (c : carries) (h : conserved) : ¬covariant :=
  fun a => WW a h s m c

variable (s M x y k a b c d t u v r : ℝ)
theorem equalProbe (h : a+y+v = a+3*y/4) (hy : 0≤y) (hv : 0≤v) :
    y=0 ∧ v=0 := by constructor <;> linarith

theorem offTarget (h : 1<x) : ¬(4*x-3*x ≤ (1:ℝ) ∧ 1≤x) := by
  rintro ⟨h1,_⟩; linarith

theorem contact (h : (2*a+b)/3=0) : b= -2*a := by linarith

theorem inversePole (e : c=x*t) : x*(c-x*t)=0 := by rw [e];ring

theorem cancel (e : a = b - 6*t*c) (g : x = y - 6*t*c) : a-x=b-y := by linarith

theorem layer (n : ℝ) :
    1-9*n+8*n*(n+1)-4*n*(n+1)*(n+2)/3 =
      -4/3*(n-1/2)*(n-1)*(n-3/2) := by ring

theorem count (h : r ≠ 0) (k1 : b ≠ 0) : (r*a)/(r*b) = a/b := by field_simp;ring

theorem cone (h : 0<x) (g : 0<y) (e : x^2=y^2) : x=y := by nlinarith

theorem scaleTwin (h : k ≠ 0) : (r/k^2)*(k*x)^2=r*x^2 := by field_simp;ring

theorem shape (h : x>0) (g : y<0) : x*y<0 := mul_neg_of_pos_of_neg h g

theorem kms (h : (1+t)^2 ≠ 0) (g : a ≠ 0) :
    (a*t^2)/(a*(1+t)^2)=t^2/(1+t)^2 := by field_simp;ring

theorem thermal : (1+t)^2-t^2=1+2*t := by ring

def opening (s M k : ℝ) := s-4*(M+k)
theorem singleMode : 4*k*opening s M k = (s-4*M)*opening s M k - opening s M k ^2 := by
  unfold opening;ring

theorem tower {ι : Type} (S : Finset ι) (p w : ι → ℝ) :
    (∑ i ∈ S, w i*(4*p i*opening s M (p i))) =
    (s-4*M)*(∑ i ∈ S, w i*opening s M (p i)) - ∑ i ∈ S, w i*opening s M (p i)^2 := by
  rw [Finset.mul_sum, ← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  rw [singleMode]
  ring

theorem mixture (h : 0<a) (g : 0<b) (e : M<x) (m : (a+b)*y=a*M+b*x) :
    M<y ∧ y<x := by
  constructor
  · apply lt_of_mul_lt_mul_left _ (show 0≤a+b by linarith)
    nlinarith
  · apply lt_of_mul_lt_mul_left _ (show 0≤a+b by linarith)
    nlinarith

def line (M a u t : ℝ) := 4*M+a*(u+t)^2
theorem bend :
    line M a u t+line M a u (-t)-2*line M a u 0 = 2*a*t^2 := by unfold line;ring

theorem vertex :
    8*a*t^2*(line M a u 0-4*M) =
    (line M a u t-line M a u (-t))^2/2 := by unfold line;ring

theorem next :
    line M a u (2*t)=3*line M a u t-3*line M a u 0+line M a u (-t) := by unfold line;ring

theorem entropyContact :
    (1-6*t)*a/(24*x) = a/(24*x)-t*a/(4*x) := by
  by_cases h : x = 0
  · simp [h]
  field_simp; ring
end
end Bridge
#print axioms Bridge.pass
#print axioms Bridge.measure
#print axioms Bridge.wwRule
#print axioms Bridge.equalProbe
#print axioms Bridge.offTarget
#print axioms Bridge.contact
#print axioms Bridge.inversePole
#print axioms Bridge.cancel
#print axioms Bridge.layer
#print axioms Bridge.count
#print axioms Bridge.cone
#print axioms Bridge.scaleTwin
#print axioms Bridge.shape
#print axioms Bridge.kms
#print axioms Bridge.thermal
#print axioms Bridge.singleMode
#print axioms Bridge.tower
#print axioms Bridge.mixture
#print axioms Bridge.bend
#print axioms Bridge.vertex
#print axioms Bridge.next
#print axioms Bridge.entropyContact
#print axioms Exchange.single
#print axioms Exchange.many
#print axioms Exchange.nonnegative
#print axioms Exchange.shrink
#print axioms Exchange.linear
#print axioms Exchange.preserve
#print axioms Exchange.firstContact
#print axioms Exchange.contact
#print axioms Exchange.conserved
#print axioms Exchange.rank
#print axioms Exchange.enclosure
#print axioms Exchange.width
#print axioms Exchange.gap
#print axioms Exchange.zeroResponse
#print axioms Exchange.spectrum
#print axioms Exchange.hidden
