import Std
namespace Contour

-- Resp on the left and right. No inverse for the strictly causal kernel is required.
theorem commutator {M : Type} [Add M] [Sub M] [Mul M] [OfNat M 1]
    (assoc : ∀ a b c : M, a*b*c=a*(b*c))
    (l : ∀ a b c : M, a*(b-c)=a*b-a*c)
    (r : ∀ a b c : M, (a-b)*c=a*c-b*c)
    (one : ∀ a : M, a*1=a) (one' : ∀ a : M, 1*a=a)
    (mix : ∀ a b c d : M, (a-b)+(c-d)=(a-d)-(b-c))
    (H T U J h t u j : M) (left : H*T=J) (right : t*h=j)
    (a : H-J*U=1) (b : h-u*j=1) :
    H*(T-t)*h + J*(U-u)*j = J-j := by
  calc
    _ = (J*h-H*j)+(J*U*j-J*(u*j)) := by
      rw [l,r,l J U u,r, left,assoc H t h, right,assoc J u j]
    _ = J*(h-u*j)-(H-J*U)*j := by rw [mix,l,r]
    _ = _ := by rw [a,b,one,one']

def total {I M : Type} [Zero M] [Add M] (f : I → M) : List I → M
  | [] => 0
  | x::xs => f x + total f xs

-- Multiplying incidence kernels cannot open a channel to an unrelated site.
theorem causal {I M : Type} [Zero M] [Add M] [Mul M]
    (zz : (0:M)+0=0) (zero : ∀ a : M, 0*a=0) (zero' : ∀ a : M, a*0=0)
    (R : I → I → Prop) (tr : ∀ i j k, R i j → R j k → R i k)
    (A B : I → I → M) (a : ∀ i j, ¬R i j → A i j=0)
    (b : ∀ i j, ¬R i j → B i j=0)
    (s : List I) (i j : I) (off : ¬R i j) :
    total (fun k => A i k * B k j) s=0 := by
  induction s with
  | nil => rfl
  | cons k s ih =>
    rw [total,ih]
    by_cases u : R i k
    · rw [b k j (fun v => off (tr i k j u v)),zero',zz]
    · rw [a i k u,zero,zz]

-- Integer coefficients on the two paths. Includes the cut test.
theorem ward (i a b j : Int) :
    (a-i)+(j-a)-((b-i)+(j-b))=0 := by omega

#print axioms commutator
#print axioms causal
#print axioms ward
end Contour

namespace Contour
-- Delay sums on a finite recorded time grid. The direct path and any
-- causal chain with the same endpoints have identical net phase lag.
def delay (t : Nat → Int) (start : Nat) (xs : List Nat) (last : Nat) : Int :=
  match xs with
  | [] => t last - t start
  | x::r => (t x - t start) + delay t x r last

theorem endpoints (t : Nat → Int) (start : Nat) (xs : List Nat) (last : Nat) :
    delay t start xs last = t last - t start := by
  induction xs generalizing start with
  | nil => rfl
  | cons x xs ih =>
    rw [delay, ih]
    omega

#print axioms endpoints
end Contour
