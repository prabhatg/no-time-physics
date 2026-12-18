; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun z () Real)
(assert
 (> y 0.0))
(assert
 (= (* z (+ (* x x) (* y y))) (- y)))
(assert
 (>= z 0.0))
(check-sat)
