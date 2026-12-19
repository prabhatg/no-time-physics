; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (- (* 2.0 x) y) 1.0))
(assert
 (= (- (* 2.0 y) x) 0.0))
(assert
 (= (- (* 2.0 a) b) 0.0))
(assert
 (= (- (* 2.0 b) a) 1.0))
(assert
 (and (distinct x a) true))
(assert
 (= (+ x y) (+ a b)))
(check-sat)
