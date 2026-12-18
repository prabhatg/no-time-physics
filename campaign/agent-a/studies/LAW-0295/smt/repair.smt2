; benchmark generated from python API
(set-info :status unknown)
(declare-fun f () Real)
(declare-fun g () Real)
(declare-fun q () Real)
(declare-fun r () Real)
(assert
 (> f 0.0))
(assert
 (< g 0.0))
(assert
 (> q 0.0))
(assert
 (> r 0.0))
(assert
 (< r 1.0))
(assert
 (= (* (* 2.0 q) (- f g)) r))
(check-sat)
