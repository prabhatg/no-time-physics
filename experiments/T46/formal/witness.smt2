(set-logic QF_NRA)
(declare-const p Real)(declare-const s Real)
(assert (and (<= 0 p) (<= p 1) (<= 0 s) (<= s 1)))
(assert (not (= (+ (* s p) (* s (- 1 p))) s)))(check-sat)
