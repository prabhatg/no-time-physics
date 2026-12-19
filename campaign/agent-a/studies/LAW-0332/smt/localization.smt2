; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (+ a b) (+ x y)))
(assert
 (and (distinct (- a b) (- x y)) true))
(assert
 (= a 1.0))
(assert
 (= b 1.0))
(assert
 (= x 2.0))
(assert
 (= y 0.0))
(check-sat)
