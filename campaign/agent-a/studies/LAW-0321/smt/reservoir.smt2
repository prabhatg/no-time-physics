; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (+ a b) (+ x y)))
(assert
 (and (distinct a x) true))
(assert
 (= y b))
(check-sat)
