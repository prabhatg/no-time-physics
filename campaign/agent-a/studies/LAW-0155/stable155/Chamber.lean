import Std

namespace Chamber

-- All entries are in units multiplied by the common denominator d.
theorem balance (d n : Int) :
    98*d-14*n = (53*d+17*n)+(45*d-31*n) ∧
    -53*d-33*n = -(53*d+17*n)-16*n ∧
    -143*d+29*n = -(45*d-31*n)-(98*d+2*n) ∧
    98*d-14*n+(-53*d-33*n)+(98*d+2*n)+(-143*d+29*n)+16*n=0 := by
  omega

theorem positive (d n : Int) (hd : 0 < d) (hn : 0 < n) (hu : n ≤ d) :
    0 < 53*d+17*n ∧ 0 < 45*d-31*n ∧ 0 < 98*d+2*n ∧ 0 < 16*n := by
  omega

def wt (b : Bool) (x : Int) : Int := if b then x else 0
def closed (i j : Bool) : Prop := i = true → j = true

theorem proper4 (x y z : Int) (hx : 0 < x) (hy : 0 < y) (hz : 0 < z)
    (a b c d : Bool) (ab : closed a b) (ad : closed a d) (cd : closed c d)
    (ne : (a || b || c || d) = true) (pr : (a && b && c && d) = false) :
    wt a (x+y) + wt b (-x) + wt c z + wt d (-y-z) < 0 := by
  cases a <;> cases b <;> cases c <;> cases d <;> simp_all [wt, closed] <;> omega

theorem proper5 (x y z w : Int) (hx : 0 < x) (hy : 0 < y) (hz : 0 < z) (hw : 0 < w)
    (a b c d e : Bool)
    (ab : closed a b) (ad : closed a d) (cd : closed c d) (eb : closed e b)
    (ne : (a || b || c || d || e) = true) (pr : (a && b && c && d && e) = false) :
    wt a (x+y) + wt b (-x-w) + wt c z + wt d (-y-z) + wt e w < 0 := by
  cases a <;> cases b <;> cases c <;> cases d <;> cases e <;> simp_all [wt, closed] <;> omega

theorem penalty (d sel div : Int) (hd : 0 < d) (hi : sel ≤ 200*d) (lo : 300*d ≤ div) :
    sel - div < 0 := by omega

#print axioms balance
#print axioms positive
#print axioms proper4
#print axioms proper5
#print axioms penalty
end Chamber
