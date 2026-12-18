; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Real)
(declare-fun r () Real)
(assert
 (>= e (/ 13.0 25.0)))
(assert
 (>= r 1.0))
(assert
 (<= (* (* e r) r) (/ 127.0 250.0)))
(check-sat)
