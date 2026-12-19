; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(assert
 (>= u 0.0))
(assert
 (<= u 1.0))
(assert
 (let ((?x43 (* u u)))
(> ?x43 1.0)))
(check-sat)
