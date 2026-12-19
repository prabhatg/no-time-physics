; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun u () Real)
(assert
 (> z 0.0))
(assert
 (> u 0.0))
(assert
 (<= u 1.0))
(assert
 (or (< (* 4.0 (+ 4.0 z)) (* 4.0 (+ 4.0 (* z u)))) (< (+ 4.0 (* z u)) 4.0)))
(check-sat)
