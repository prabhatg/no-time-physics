; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun t () Real)
(declare-fun y () Real)
(assert
 (> p 0.0))
(assert
 (> t 0.0))
(assert
 (> y 0.0))
(assert
 (>= (* (* (- p) t) y) 0.0))
(check-sat)
