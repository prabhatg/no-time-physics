; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun v () Real)
(assert
 (= a 1.0))
(assert
 (= b (- 1.0)))
(assert
 (= (* (+ (+ 1.0 a) b) v) 1.0))
(assert
 (= v 1.0))
(check-sat)
