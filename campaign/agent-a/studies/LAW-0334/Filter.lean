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
