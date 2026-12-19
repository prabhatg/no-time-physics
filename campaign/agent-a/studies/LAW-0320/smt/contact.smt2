; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun w () Real)
(declare-fun c () Real)
(declare-fun q () Real)
(assert
 (= v 1.0))
(assert
 (= w 2.0))
(assert
 (= c (- 1.0)))
(assert
 (= q 1.0))
(assert
 (< v w))
(assert
 (> (* (* (* (+ (/ 1.0 2.0) c) q) q) v) (* (* (* (+ (/ 1.0 2.0) c) q) q) w)))
(check-sat)
