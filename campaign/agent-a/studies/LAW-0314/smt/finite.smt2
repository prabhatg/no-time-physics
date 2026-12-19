; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun v () Real)
(declare-fun w () Real)
(assert
 (>= u 0.0))
(assert
 (>= (/ 1.0 2.0) u))
(assert
 (>= v 0.0))
(assert
 (= v (+ w (* u v))))
(assert
 (let ((?x51 (* 2.0 w)))
(> v ?x51)))
(check-sat)
