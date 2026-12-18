; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Real)
(declare-fun d () Real)
(declare-fun m () Real)
(assert
 (> e 0.0))
(assert
 (<= e (/ 13.0 25.0)))
(assert
 (> d (/ 153.0 250.0)))
(assert
 (<= m (/ 27.0 200.0)))
(assert
 (<= d (+ e (/ (* m e) (/ 197.0 250.0)))))
(check-sat)
