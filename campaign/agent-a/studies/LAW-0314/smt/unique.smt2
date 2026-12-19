; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun r () Real)
(assert
 (> z 0.0))
(assert
 (>= x 0.0))
(assert
 (<= x y))
(assert
 (<= y 1.0))
(assert
 (>= (* (+ 1.0 (* z x)) r) 1.0))
(assert
 (= (* (+ 1.0 z) r) 1.0))
(assert
 (or (and (distinct x 1.0) true) (and (distinct y 1.0) true)))
(check-sat)
