(set-logic QF_NRA)
; u and v denote squared A and B attraction-to-hopping ratios, r denotes the squared scaling multiplier.
(declare-const u Real)(declare-const v Real)(declare-const r Real)
(assert (and (> u 0) (> v u) (>= r 0)))
(define-fun determinant () Real (- (* v v (+ 16 (* u r))) (* u u (+ 16 (* v r)))))
(push)(assert (not (= determinant (* (- v u) (+ (* 16 (+ v u)) (* u v r))))))(check-sat)(pop)
(push)(assert (<= determinant 0))(check-sat)(pop)
