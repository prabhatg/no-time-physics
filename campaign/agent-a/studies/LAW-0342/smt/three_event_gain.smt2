; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun m () Real)
(assert
 (= x 3.0))
(assert
 (= y 3.0))
(assert
 (= z (- 4.0)))
(assert
 (> m 0.0))
(assert
 (< (- z (* (* m x) y)) (- 100.0)))
(check-sat)
