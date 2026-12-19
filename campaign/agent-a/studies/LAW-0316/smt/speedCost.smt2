; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Real)
(declare-fun f () Real)
(declare-fun u () Real)
(declare-fun v () Real)
(assert
 (= m 1.0))
(assert
 (= f 1.0))
(assert
 (= u 1.0))
(assert
 (= (/ 1.0 2.0) v))
(assert
 (and (distinct u v) true))
(check-sat)
