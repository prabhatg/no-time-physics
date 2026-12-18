; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Real)
(declare-fun r () Real)
(assert
 (> e (/ 29.0 10.0)))
(assert
 (>= r 1.0))
(assert
 (<= (* (* e r) r) (/ 381.0 250.0)))
(check-sat)
