; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun v () Real)
(declare-fun u () Real)
(assert
 (= t 1.0))
(assert
 (= u (+ v t)))
(assert
 (= v 0.0))
(assert
 (and (distinct u v) true))
(check-sat)
