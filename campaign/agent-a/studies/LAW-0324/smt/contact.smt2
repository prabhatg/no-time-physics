; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= a 0.0))
(assert
 (= b 1.0))
(assert
 (= x 1.0))
(assert
 (= y (+ x (* 8.0 b))))
(assert
 (and (distinct x y) true))
(check-sat)
