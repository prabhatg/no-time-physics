; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun u () Real)
(declare-fun v () Real)
(assert
 (= a 2.0))
(assert
 (= u 1.0))
(assert
 (= (- v u) (+ (+ (- v) u) (* a v))))
(check-sat)
