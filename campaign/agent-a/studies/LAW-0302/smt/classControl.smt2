; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Real)
(declare-fun d () Real)
(declare-fun m () Real)
(assert
 (= e (/ 51.0 100.0)))
(assert
 (= d (/ 153.0 250.0)))
(assert
 (= m (/ 1.0 5.0)))
(assert
 (<= d (+ e (/ (* m e) (/ 197.0 250.0)))))
(check-sat)
