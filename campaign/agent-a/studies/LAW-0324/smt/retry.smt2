; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= (* 147.0 x) 20.0))
(assert
 (= (* 59613.0 y) 8168.0))
(assert
 (= x y))
(check-sat)
