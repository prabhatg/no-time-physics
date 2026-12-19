; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (>= x 0.0))
(assert
 (>= y 0.0))
(assert
 (or (< (+ 1.0 (* 3.0 x)) 1.0) (< (/ (+ z y) 2.0) (/ z 2.0))))
(check-sat)
