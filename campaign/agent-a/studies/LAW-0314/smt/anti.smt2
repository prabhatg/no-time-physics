; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= (/ 1.0 2.0) x))
(assert
 (= a (- 1.0 (* 2.0 x))))
(assert
 (= b (+ a (/ (* x x) 2.0))))
(assert
 (and (distinct a b) true))
(check-sat)
