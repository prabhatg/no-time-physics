; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= (* 5.0 x) 4.0))
(assert
 (= (* 6.0 y) 5.0))
(assert
 (and (distinct x y) true))
(assert
 (= (* (* 3.0 x) y) 2.0))
(check-sat)
