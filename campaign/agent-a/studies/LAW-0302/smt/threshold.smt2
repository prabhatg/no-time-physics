; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Real)
(declare-fun r () Real)
(assert
 (= e (/ 26667.0 50000.0)))
(assert
 (> r (/ 169.0 100.0)))
(assert
 (< r (/ 1691.0 1000.0)))
(assert
 (= (* (* e r) r) (/ 152363.0 100000.0)))
(check-sat)
