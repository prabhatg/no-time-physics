; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= (* 5.0 x) 6.0))
(assert
 (= (* 4.0 y) 5.0))
(assert
 (= x y))
(check-sat)
