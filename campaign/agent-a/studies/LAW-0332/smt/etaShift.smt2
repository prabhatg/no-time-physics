; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (= a 1.0))
(assert
 (= b 2.0))
(assert
 (= (* (* 4.0 a) x) 1.0))
(assert
 (= (* (* 4.0 b) y) 1.0))
(assert
 (and (distinct x y) true))
(check-sat)
