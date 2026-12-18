; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun u () Real)
(declare-fun z () Real)
(assert
 (= m 2.0))
(assert
 (= u (/ 43.0 125.0)))
(assert
 (< z 0.0))
(assert
 (= (+ (* z (+ z m)) (* u m)) 0.0))
(check-sat)
