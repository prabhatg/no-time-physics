; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun m () Real)
(declare-fun x () Real)
(assert
 (> y 0.0))
(assert
 (>= m 0.0))
(assert
 (= (+ (+ (+ x y) m) (- y x)) 0.0))
(check-sat)
