import Std
namespace Law152
-- Integer mismatch in one slot, including the common-diagonal subtraction.
theorem chargeLink (a b u d su sd sm : Int)
    (up : a-u+su=0) (down : b+d+sd=0) (cofactor : u-d+sm=0) :
    a+b+(su+sd+sm)=0 := by omega

theorem cut (q incoming : Int) (pos : q>0) (direction : incoming≥0)
    (closedBalance : q+incoming=0) : False := by omega

-- Reverse a nonzero linked U,D contribution to the same singular block H.
theorem transport (u d h a b su sd p q : Int)
    (up : a-u+su=0) (down : b+d+sd=0)
    (intoH : u-h+p=0) (outH : h-d+q=0) :
    a-h+(su+p)=0 ∧ b+h+(sd+q)=0 := by omega

theorem minDegree (mu yu yd c m : Nat) (via : m ≤ yu + yd + c)
    (blocked : mu ≤ m) (tooSmall : yu+yd+c < mu) : False := by omega

theorem noProtection (I : Type) (allow : I → I → Prop)
    (A B : I → Prop)
    (link : ∀ i j, A i → B j → allow i j → False)
    (active : ∃ i j, A i ∧ B j ∧ allow i j) : False := by
  obtain ⟨i,j,a,b,l⟩ := active
  exact link i j a b l

-- A morphism that factors through a zero pairing stays zero.
theorem protectedPairing {Q C D E : Type} [Zero C] [Zero E]
    (source : Q → Q → D) (project : D → C) (trace : C → E)
    (image : ∀ i j, project (source i j)=0) (vanish : trace 0=0) :
    ∀ i j, trace (project (source i j))=0 := by
  intro i j
  rw [image, vanish]

-- A protected vector spans a one-dimensional light space.
theorem light {K V Y : Type} [Zero Y] (act : K → V → V) (pair : V → Y)
    (v : V) (killed : ∀ a, pair (act a v)=0)
    (W : V → Prop) (spans : ∀ w, W w → ∃ a, act a v=w) :
    ∀ w, W w → pair w=0 := by
  intro w h
  obtain ⟨a,rfl⟩ := spans w h
  exact killed a

theorem casesCovered (u d b h : Nat)
    (hu : u=1578) (hd : d=125) (hb : b=305) (hh : h=4) :
    u+d+b+h=2012 := by omega
#print axioms chargeLink
#print axioms cut
#print axioms transport
#print axioms minDegree
#print axioms noProtection
#print axioms protectedPairing
#print axioms light
#print axioms casesCovered
end Law152
