; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun w () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= v 1.0))
(assert
 (= w 2.0))
(assert
 (= b (- 1.0)))
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (< (* (* (* b v) w) (^ (- x y) 2.0)) 0.0))
(check-sat)
