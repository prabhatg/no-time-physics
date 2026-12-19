; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun k () Real)
(assert
 (= x y))
(assert
 (and (distinct (* k (- x y)) 0.0) true))
(check-sat)
