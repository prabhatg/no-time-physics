import Std
namespace Mixer
-- Counts are integers on a common scale. Three absolute deviations cost 2δ.
theorem three (x y z d : Int) (h : x+y+z=0)
    (a : -d≤x ∧ x≤d) (b : -d≤y ∧ y≤d) (c : -d≤z ∧ z≤d) :
    x.natAbs + y.natAbs + z.natAbs ≤ 2*d := by omega

theorem projection (a b leak ret : Int)
    (h : -ret≤a ∧ a≤ret) (k : -leak≤b ∧ b≤leak) :
    -(ret+leak)≤a+b ∧ a+b≤ret+leak := by omega

theorem trace_budget (a b c e : Int) (h : a+b+c=3*e)
    (ha : 0≤a) (hb : 0≤b) (hc : 0≤c) :
    a≤3*e ∧ b≤3*e ∧ c≤3*e := by omega

theorem no_hidden_budget (a b c : Int) (h : a+b+c=0)
    (ha : 0≤a) (hb : 0≤b) (hc : 0≤c) :
    a=0 ∧ b=0 ∧ c=0 := by omega

theorem truncated (n : Nat) : ∃ a b c : Nat, a+b=0 ∧ a+b+c>n :=
    ⟨0,0,n+1,by omega⟩

theorem robust (r u v t d e : Int) (hr : -t≤r ∧ r≤t)
    (hu : -2*d≤u ∧ u≤2*d) (hv : -e≤v ∧ v≤e) :
    -(t+2*d+e)≤r+u+v ∧ r+u+v≤t+2*d+e := by omega

theorem two_worlds (x y guess tol : Int) (h : x-y>2*tol) :
    x-guess>tol ∨ guess-y>tol := by omega

-- Two rotations with (cos,sin)=(3,4)/5. w=(15,−12,−16)/25,
-- r=e0, s=(15,12,16)/25, d=s. Reflect the third coordinate.
def V := Int × Int × Int
def flip (x : V) : V := (x.1,x.2.1,-x.2.2)
def dot (x y : V) := x.1*y.1+x.2.1*y.2.1+x.2.2*y.2.2
def w : V := (15,-12,-16)
def r : V := (25,0,0)
def s : V := (15,12,16)
def d : V := s
theorem undo (x : V) : flip (flip x) = x := by
  rcases x with ⟨a,b,c⟩
  simp [flip]
theorem isometry (x y : V) : dot (flip x) (flip y) = dot x y := by
  simp [dot,flip,Int.neg_mul_neg]
theorem quiet (x y : Int) : flip (x,y,0) = (x,y,0) := by simp [flip]
theorem norm : dot w w=625 ∧ dot s s=625 ∧ dot r r=625 := by decide
theorem c1 : dot r d=dot r (flip d) := by decide
theorem c2 : dot s d=dot (flip s) (flip d) := by decide
theorem target : dot w d = -175 ∧ dot w (flip d) = 337 := by decide
theorem split : dot w (flip d) - dot w d = 512 := by decide
theorem recurrence : w.1+s.1=30 ∧ w.2.1+s.2.1=0 ∧ w.2.2+s.2.2=0 := by decide
theorem broken : w.2.2+(flip s).2.2 = -32 := by decide
theorem echo_loss : (16:Int)^2 - (16-2*5)^2 = 220 := by decide

theorem source (j h : Int) (a : 0≤j ∧ j≤2) (b : 0≤h ∧ h≤1) :
    2≤6-j-2*h ∧ 6-j-2*h≤6 := by omega
theorem low (j k l h : Int) (a : 0≤j ∧ j≤2)
    (b : 0≤k ∧ k≤1) (c : 0≤l ∧ l≤1) (u : 0≤h ∧ h≤1) :
    3+j-k-l+2*h<2 ↔ j=0 ∧ k=1 ∧ l=1 ∧ h=0 := by omega
theorem receiver (j k l h f : Int) (a : 0≤j ∧ j≤2)
    (b : 0≤k ∧ k≤1) (c : 0≤l ∧ l≤1) (u : 0≤h ∧ h≤1)
    (v : 0≤f ∧ f≤1) (enabled : f=1 → 3+j-k-l+2*h≥2) :
    0≤3+j-k-l+2*h-2*f ∧ 3+j-k-l+2*h-2*f≤9 := by omega
theorem conserved (j k l h f : Int) :
    (6-j-2*h)+(3+j-k-l+2*h-2*f)+k+l+2*f=9 := by omega
theorem parity (j : Nat) : j%2=(j+2)%2 := by omega
theorem single (a b c f : Nat) (h : a+b+c+f=1) :
    (f=1 ∧ a+b+c=0) ∨ (f=0 ∧ a+b+c=1) := by omega
theorem dc (x y z t k : Int) :
    ((x-k)-(z-k),(t-k)-(y-k)) = (x-z,t-y) := by
  simp only [Prod.mk.injEq]
  omega
theorem scaled_cost : (1409286144:Nat)+6643843277<16508640769 := by decide
end Mixer
