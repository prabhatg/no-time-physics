; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (>= x (/ 366.0 625.0)))
(assert
 (>= y (- x (/ 1.0 20.0))))
(assert
 (<= (* y y) (/ 143.0 500.0)))
(check-sat)
