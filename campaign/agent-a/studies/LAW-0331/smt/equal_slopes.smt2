; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun v () Real)
(declare-fun w () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun u () Real)
(assert
 (= b 1.0))
(assert
 (= v 2.0))
(assert
 (= w 3.0))
(assert
 (= x y))
(assert
 (= x 1.0))
(assert
 (= u 0.0))
(assert
 (= (* u (+ v w)) (* (* (* b v) w) (^ (- x y) 2.0))))
(check-sat)
