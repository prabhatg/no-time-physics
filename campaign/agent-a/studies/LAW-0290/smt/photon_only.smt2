; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(assert
 (>= t 0.0))
(assert
 (<= t 1.0))
(assert
 (> (* (* (* 27.0 t) t) (- 1.0 t)) 4.0))
(check-sat)
