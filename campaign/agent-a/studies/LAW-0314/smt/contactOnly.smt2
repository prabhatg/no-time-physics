; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun x () Real)
(declare-fun r () Real)
(assert
 (= z 0.0))
(assert
 (> (/ 1.0 2.0) x))
(assert
 (>= x 0.0))
(assert
 (= r 1.0))
(assert
 (= (* (+ 1.0 (* z x)) r) 1.0))
(check-sat)
