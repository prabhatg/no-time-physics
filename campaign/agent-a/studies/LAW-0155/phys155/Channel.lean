import Std
namespace Channels155

-- An entry with T_i and F_j in the down sector supplies a T_i T_2 T_4 F_j
-- permission. On the full branch S25 also gives a T_i F_j F_45 permission.
theorem linked (ti fj t2 t4 slot5 h s25 dressing common : Int)
    (hd : h = t2+t4) (s : s25 = t2-slot5)
    (allowed : ti+fj+h+dressing=common) :
    ti+t2+t4+fj+dressing=common ∧
    ti+fj+(t4+slot5)+s25+dressing=common := by omega

-- A missing slot cannot be supplied by more insertions pointing out of it.
theorem absent (incoming outgoing : Nat) (vacant : incoming = 0)
    (target : incoming = outgoing+1) : False := by omega

-- A zero 2 by 2 block in a 3 by 3 matrix rules out a determinant term.
theorem noMatching (p : Fin 3 → Fin 3) (inj : ∀ {i j}, p i=p j → i=j)
    (allowed : ∀ i, i.val < 2 → (p i).val ≥ 2) : False := by
  have a := allowed 0 (by decide)
  have b := allowed 1 (by decide)
  have eq : p 0 = p 1 := by omega
  have h := inj eq
  exact (by decide : (0 : Fin 3) ≠ 1) h

-- The equality from integration by parts and fiber annihilation are hypotheses.
-- Swapping which exact pair is integrated out cannot restore a nonzero exchange.
theorem channel {K : Type} [Zero K] [Neg K] (neg0 : -(0:K)=0)
    (left right : K) (ibp : right = -left) (fiber : left = 0) :
    right = 0 := by
  rw [ibp, fiber, neg0]

#print axioms linked
#print axioms absent
#print axioms noMatching
#print axioms channel
end Channels155
