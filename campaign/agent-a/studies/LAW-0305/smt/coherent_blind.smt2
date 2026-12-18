; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= x y))
(assert
 (= x 0.0))
(assert
 (= y (/ 1.0 25.0)))
(check-sat)
