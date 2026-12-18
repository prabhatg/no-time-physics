; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (> c 0.0))
(assert
 (= (* c x) (* c y)))
(assert
 (and (distinct x y) true))
(check-sat)
