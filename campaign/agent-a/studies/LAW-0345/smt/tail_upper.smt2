; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun c () Real)
(assert
 (> u 0.0))
(assert
 (< u 1.0))
(assert
 (>= c (- 1.0)))
(assert
 (<= c 1.0))
(assert
 (> (+ (- 1.0 (* (* 2.0 u) c)) (* u u)) (^ (+ 1.0 u) 2.0)))
(check-sat)
