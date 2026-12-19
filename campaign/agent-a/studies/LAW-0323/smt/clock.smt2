; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (< x y))
(assert
 (= (* x 2.0) y))
(check-sat)
