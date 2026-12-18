; benchmark generated from python API
(set-info :status unknown)
(declare-fun f () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (> f 0.0))
(assert
 (= (* (* f f) (- x y)) 0.0))
(assert
 (and (distinct x y) true))
(check-sat)
