import Std
namespace Guide
-- Intensities too weak. Work in common-denominator units of weight.
def f (a b c : Int) := 12*a - 16*b - 3*c
def g (a b c : Int) := 77*a + 224*b - 88*c
def h (a b c : Int) := 8*a + 15*b - 24*c
theorem hidden (a b c t : Int) :
    (a+13*t)+(b+15*t)+(c-28*t)=a+b+c ∧
    f (a+13*t) (b+15*t) (c-28*t)=f a b c := by
  unfold f
  omega
theorem split (a b c t : Int) (ht : t ≠ 0) :
    g (a+13*t) (b+15*t) (c-28*t) ≠ g a b c := by
  unfold g
  omega
theorem pilots (a b c i j k : Int)
    (p : a+b+c=i+j+k) (q : f a b c=f i j k) (r : g a b c=g i j k) :
    a=i ∧ b=j ∧ c=k := by
  unfold f at q
  unfold g at r
  omega
theorem unseen (a b c i j k : Int)
    (p : a+b+c=i+j+k) (q : f a b c=f i j k) (r : h a b c=h i j k) :
    a=i ∧ b=j ∧ c=k := by
  unfold f at q
  unfold h at r
  omega
theorem witness : f 4 4 32 = f 17 19 4 ∧ g 4 4 32 ≠ g 17 19 4 := by decide
-- C3 = (63/64)^4 * D(.6,S) * D(.3,32/15) / 8, D=1-Re R.
-- S=a/b, x=m/n. D = top/bot.
def top (m n a : Int) := (4*n*n-m*m)*a*a
def bot (m n a b : Int) := 2*n*(n*b*b-m*a*b+n*a*a)
def num (a : Int) := 63^4 * top 3 5 a * top 3 10 32
def den (a b : Int) := 8 * 64^4 * bot 3 5 a b * bot 3 10 32 15
def inside (a b lo hi : Int) : Bool :=
  decide (0 < den a b ∧ lo * den a b < 1000000 * num a ∧ 1000000 * num a < hi * den a b)
theorem weak : inside 5 12 72743 72744 = true := by decide
theorem strong : inside 5 3 386997 386998 = true := by decide
theorem first : inside (-2087) 3696 74438 74439 = true := by decide
theorem second : inside 53077 14784 425056 425057 = true := by decide
theorem minimax (a b y e : Int)
    (p : y-a ≤ e) (q : b-y ≤ e) : b-a ≤ 2*e := by omega
theorem robust (a b e : Int) (p : a < 74439) (q : b > 425056)
    (r : b-a ≤ 2*e) : e > 175308 := by omega
theorem miss (good bad : Int) (p : good+bad=64) :
    good*good + 2*good*bad + bad*bad = 4096 := by
  have w : good*good + 2*good*bad + bad*bad = (good+bad)*(good+bad) := by
    rw [Int.add_mul, Int.mul_add, Int.mul_add, Int.mul_comm bad good, Int.mul_assoc 2]
    omega
  rw [w,p]
  decide
end Guide
