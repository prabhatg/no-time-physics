; benchmark generated from python API
(set-info :status unknown)
(declare-fun h () Real)
(declare-fun k () Real)
(declare-fun r () Real)
(assert
 (= (- (- (* 1.0 r) (* 0.0 k)) (* 2.0 h)) 0.0))
(assert
 (= (- (- (* (- 1.0) r) (* 0.0 k)) (* 2.0 h)) 0.0))
(assert
 (= (- (- (* 0.0 r) (* 2.0 k)) (* (- 2.0) h)) 0.0))
(assert
 (or (and (distinct h 0.0) true) (and (distinct k 0.0) true) (and (distinct r 0.0) true)))
(check-sat)
