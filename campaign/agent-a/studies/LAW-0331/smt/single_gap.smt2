; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= x y))
(assert
 (= x 1.0))
(assert
 (= a 2.0))
(assert
 (= b 3.0))
(assert
 (and (distinct (+ x a) (+ y b)) true))
(check-sat)
