; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun q () Real)
(declare-fun x () Real)
(assert
 (>= r 1.0))
(assert
 (>= q 0.0))
(assert
 (<= q 1.0))
(assert
 (let ((?x46 (* x r)))
 (= ?x46 (- (+ (* q r) 1.0) q))))
(assert
 (or (< x q) (> x 1.0)))
(check-sat)
