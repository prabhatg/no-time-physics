(set-logic QF_NRA)
(declare-const r Real)(declare-const c Real)
(assert (and (> r 0) (< r 1) (<= (- 1) c) (<= c 1)))
(assert (<= (+ 1 (* r r) (* (- 2) r c)) 0))(check-sat)
