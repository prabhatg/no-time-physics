; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun m () Real)
(declare-fun n () Real)
(assert
 (= x 0.0))
(assert
 (= y 1.0))
(assert
 (= m 1.0))
(assert
 (= n 1.0))
(assert
 (= (+ (* m x) (* n y)) (+ (* m y) (* n x))))
(check-sat)
