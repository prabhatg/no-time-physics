; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (< y 0.0))
(assert
 (= (* (* 4.0 x) y) 1.0))
(check-sat)
