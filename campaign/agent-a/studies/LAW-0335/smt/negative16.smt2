; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(assert
 (let ((?x22 (* 1000000.0 r)))
 (>= ?x22 (- 56356.0))))
(assert
 (let ((?x22 (* 1000000.0 r)))
 (<= ?x22 (- 56355.0))))
(assert
 (>= r 0.0))
(check-sat)
