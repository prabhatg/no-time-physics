; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (> y 0.0))
(assert
 (= (* x 100.0) y))
(assert
 (> x 0.0))
(check-sat)
