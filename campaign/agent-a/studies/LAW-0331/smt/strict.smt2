; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun v () Real)
(declare-fun w () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (> b 0.0))
(assert
 (> v 0.0))
(assert
 (> w 0.0))
(assert
 (and (distinct x y) true))
(assert
 (= (* (* (* b v) w) (^ (- x y) 2.0)) 0.0))
(check-sat)
