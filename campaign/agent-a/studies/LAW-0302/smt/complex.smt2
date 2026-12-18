; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun u () Real)
(declare-fun z () Real)
(assert
 (> m 0.0))
(assert
 (let ((?x43 (* 4.0 u)))
 (> ?x43 m)))
(assert
 (= (+ (* z (+ z m)) (* u m)) 0.0))
(check-sat)
