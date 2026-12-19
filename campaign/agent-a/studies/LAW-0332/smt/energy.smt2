; benchmark generated from python API
(set-info :status unknown)
(declare-fun w () Real)
(declare-fun v () Real)
(declare-fun u () Real)
(assert
 (= (+ (+ u v) w) 0.0))
(assert
 (< u 0.0))
(assert
 (= w 0.0))
(assert
 (<= v 0.0))
(check-sat)
