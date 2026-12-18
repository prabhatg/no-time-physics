; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(assert
 (>= p 3.0))
(assert
 (or (<= (- p 1.0) 0.0) (<= (- (* 4.0 p) 5.0) 0.0)))
(check-sat)
