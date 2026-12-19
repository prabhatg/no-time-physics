; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun p () Real)
(assert
 (> r 0.0))
(assert
 (= p (- r)))
(assert
 (>= (+ r (* 3.0 p)) 0.0))
(check-sat)
