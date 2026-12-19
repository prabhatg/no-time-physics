; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun t () Real)
(declare-fun x () Real)
(declare-fun q () Real)
(assert
 (> k 0.0))
(assert
 (> t 0.0))
(assert
 (> x 0.0))
(assert
 (<= q k))
(assert
 (= (* (+ (* x x) k) (+ 1.0 (* t x))) q))
(check-sat)
