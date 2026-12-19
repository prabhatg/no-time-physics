; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= a b))
(assert
 (= x (+ (* 2.0 a) 3.0)))
(assert
 (= y (+ (* 2.0 b) 3.0)))
(assert
 (and (distinct x y) true))
(check-sat)
