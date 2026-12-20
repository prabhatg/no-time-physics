; benchmark generated from python API
(set-info :status unknown)
(declare-fun w () Real)
(declare-fun t () Real)
(assert
 (>= w 0.0))
(assert
 (> (* (* (* (* (- t 3.0) t) t) w) (- 3.0 t)) 0.0))
(check-sat)
