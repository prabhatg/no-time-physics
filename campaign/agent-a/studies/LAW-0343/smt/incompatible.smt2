; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun y () Real)
(assert
 (>= (* (* 4.0 y) z) 1.0))
(assert
 (> y 0.0))
(assert
 (> (/ 1.0 1000.0) y))
(assert
 (<= z 250.0))
(check-sat)
