; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun r () Real)
(assert
 (>= p 0.0))
(assert
 (<= p 1.0))
(assert
 (>= q 0.0))
(assert
 (<= q 1.0))
(assert
 (>= r 0.0))
(assert
 (<= r p))
(assert
 (<= r q))
(assert
 (>= (+ (- (- 1.0 p) q) r) 0.0))
(assert
 (and (distinct (+ (- p r) r) p) true))
(check-sat)
