; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun m () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (> k 0.0))
(assert
 (> m 0.0))
(assert
 (= (+ (* (* k x) x) (* (* m y) y)) 0.0))
(assert
 (or (and (distinct x 0.0) true) (and (distinct y 0.0) true)))
(check-sat)
