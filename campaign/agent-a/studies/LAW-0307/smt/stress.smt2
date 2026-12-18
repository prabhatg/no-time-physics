; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= x (- y)))
(assert
 (= a b))
(assert
 (and (distinct (+ (* x a) (* y b)) 0.0) true))
(check-sat)
