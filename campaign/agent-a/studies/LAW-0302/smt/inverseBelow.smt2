; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Real)
(declare-fun r () Real)
(assert
 (>= e (/ 533.0 1000.0)))
(assert
 (<= e (/ 267.0 500.0)))
(assert
 (= r (/ 3.0 2.0)))
(assert
 (>= (* (* e r) r) (/ 1523.0 1000.0)))
(check-sat)
