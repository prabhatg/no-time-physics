; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= c 1.0))
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (and (distinct (* (* c x) x) (* (* c y) y)) true))
(check-sat)
