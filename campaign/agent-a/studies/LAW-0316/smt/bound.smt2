; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun d () Real)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun r () Real)
(declare-fun f () Real)
(assert
 (> m 0.0))
(assert
 (>= p d))
(assert
 (>= q d))
(assert
 (>= f r))
(assert
 (< (+ f (* m (+ p q))) (+ r (* (* 2.0 m) d))))
(check-sat)
