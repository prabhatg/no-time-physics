; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun m () Real)
(assert
 (and (distinct x y) true))
(assert
 (> m 0.0))
(assert
 (= (* m x) (* m y)))
(check-sat)
