; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (> x 1.0))
(assert
 (= x (+ 1.0 (/ (* 3.0 y) 4.0))))
(assert
 (= x (+ (+ 1.0 y) z)))
(assert
 (> y 0.0))
(assert
 (< z 0.0))
(check-sat)
