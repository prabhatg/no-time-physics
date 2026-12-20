; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (> t 0.0))
(assert
 (< x 0.0))
(assert
 (> y 0.0))
(assert
 (= (* t z) (- y x)))
(assert
 (<= z 0.0))
(check-sat)
