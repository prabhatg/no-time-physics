(set-logic QF_NRA)
; For three orthogonal signed axes the scalar triple term changes with parity.
(declare-const c Real) (declare-const s Real)
(assert (> s 0))
(assert (= (+ (* c c c) (* s s s)) (- (* c c c) (* s s s))))
(check-sat)
