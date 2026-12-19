; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (and (distinct a b) true))
(assert
 (= (- a b) (- x y)))
(assert
 (and (distinct x a) true))
(check-sat)
