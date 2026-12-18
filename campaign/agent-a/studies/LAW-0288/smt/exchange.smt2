; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun n () Real)
(declare-fun m () Real)
(assert
 (and (distinct x y) true))
(assert
 (= (+ (* m x) (* n y)) (+ (* m y) (* n x))))
(assert
 (and (distinct m n) true))
(check-sat)
