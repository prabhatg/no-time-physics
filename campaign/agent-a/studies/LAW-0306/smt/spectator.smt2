; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Int)
(declare-fun n () Int)
(declare-fun q () Int)
(assert
 (= m 1))
(assert
 (= n 1))
(assert
 (= q (- 1)))
(assert
 (= (+ (+ m n) q) m))
(assert
 (and (distinct n 0) true))
(check-sat)
