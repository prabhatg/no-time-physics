import Std
namespace Flux

theorem quadratic (f : Nat → Int) (d : Int) (z : f 0=0) (u : f 1=d)
    (step : ∀ n, f (n+2)-2*f (n+1)+f n=2*d) (n : Nat) :
    f n=d*((n:Int)*n) ∧ f (n+1)=d*(((n:Int)+1)*(n+1)) := by
  induction n with
  | zero => simp [z,u]
  | succ n ih =>
    have h := step n
    simp only [Int.natCast_succ]
    rw [show (n:Int)+1+1=n+2 by omega]
    refine ⟨ih.2, ?_⟩
    change f (n+2)=_
    have p := ih.2
    have q := ih.1
    simp only [Int.add_mul,Int.mul_add,Int.mul_assoc,Int.one_mul,Int.mul_one] at p ⊢
    rw [Int.mul_comm (n:Int) 2,Int.mul_left_comm d 2]
    omega

theorem p2 (x : Int) : 2+(x-2)*1-0=x := by simp; omega
theorem p3 (x : Int) : 2+(x-2)*x-1=(x-1)*(x-1) := by
  simp only [Int.mul_sub,Int.sub_mul,Int.mul_one,Int.one_mul]; omega

theorem rectangle (x n : Int) (lo : 0≤x) (hi : x≤4*n) :
    (x-n)*(x-n)≤n*n+2*(n*x) := by
  have v := Int.mul_le_mul_of_nonneg_right hi lo
  rw [Int.mul_assoc] at v
  simp only [Int.mul_sub,Int.sub_mul,Int.mul_comm x n]
  omega

theorem aggregate (f g : Int → Int) (p : ∀ x,f x≤g x) (l : List Int) :
    (l.map f).sum≤(l.map g).sum := by
  induction l with
  | nil => simp
  | cons a l ih => simp only [List.map_cons,List.sum_cons]; exact Int.add_le_add (p a) ih

theorem saturation (l : List Int) (c : Int) (hi : ∀ x∈l,x≤c)
    (s : l.sum=(l.length:Int)*c) : ∀ x∈l,x=c := by
  have bound : ∀ k : List Int, (∀ x∈k, x≤c) → k.sum≤(k.length:Int)*c := by
    intro k
    induction k with
    | nil => simp
    | cons a k ih =>
      intro h
      have v := ih (fun x hx => h x (by simp [hx]))
      have u := h a (by simp)
      simp only [List.sum_cons,List.length_cons,Int.natCast_add,Int.natCast_one,Int.add_mul,Int.one_mul]
      omega
  induction l with
  | nil => simp
  | cons a l ih =>
    have low := hi a (by simp)
    have h : ∀ x∈l,x≤c := fun x hx => hi x (by simp [hx])
    have g := bound l h
    simp only [List.sum_cons,List.length_cons,Int.natCast_add,Int.natCast_one,Int.add_mul,Int.one_mul] at s
    intro x hx
    rcases List.mem_cons.mp hx with e|e
    · omega
    · exact ih h (by omega) x e

theorem shift (n : Int) :
    (n+2)*(n+2)+2*((n-1)*(n-1))-3*(n*n)=6 := by
  simp only [Int.add_mul,Int.mul_add,Int.mul_sub,Int.sub_mul,Int.mul_one,Int.one_mul]
  rw [Int.mul_comm n 2]; omega

theorem steps (n : Int) : (2*n+1)+(2-4*n)+(2*n+3)=6 := by omega
theorem holdout (a b c : Int) (total : a+b+c=6) (p : a=1) (q : b=2) :
    c=3 := by omega

theorem curvature (a b c d : Int) :
    d+2*a-3*b=2*(c-2*b+a)+(d-2*c+b) := by omega

theorem reverse (a b : Int) (r : a= -b) : a+b=0 := by omega
theorem calibrate (x d : Int) (h : x=6+6*d) (u : 4-4*d=4) : x=6 := by omega
theorem capacity (x n : Nat) (h : x+6≤n) : 6≤n := by omega

theorem translation (j k : Int) :
    (j+k)*(j+k)-j*j=k*k+2*(j*k) := by
  simp only [Int.add_mul,Int.mul_add,Int.mul_comm k j]; omega
theorem orthogonal (w c a : Int) (h : w=a+2*c) : w=a ↔ c=0 := by omega
theorem loss (n good bad missing : Nat) (h : n=good+bad+missing) :
    good≤n ∧ n-good=bad+missing := by omega
end Flux
#print axioms Flux.quadratic
#print axioms Flux.p2
#print axioms Flux.p3
#print axioms Flux.rectangle
#print axioms Flux.aggregate
#print axioms Flux.saturation
#print axioms Flux.shift
#print axioms Flux.steps
#print axioms Flux.holdout
#print axioms Flux.curvature
#print axioms Flux.reverse
#print axioms Flux.calibrate
#print axioms Flux.capacity
#print axioms Flux.translation
#print axioms Flux.orthogonal
#print axioms Flux.loss
