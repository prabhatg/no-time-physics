; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= a b))
(assert
 (= x (- y)))
(assert
 (and (distinct (+ (* a x) (* b y)) 0.0) true))
(check-sat)
