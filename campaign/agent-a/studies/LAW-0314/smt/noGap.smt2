; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun r () Real)
(assert
 (= z 1.0))
(assert
 (= x 1.0))
(assert
 (> y 1.0))
(assert
 (= (* (+ 1.0 (* z x)) r) 1.0))
(check-sat)
