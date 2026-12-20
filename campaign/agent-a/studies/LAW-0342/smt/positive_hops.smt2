; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (+ (* 2.0 a) b) 2.0))
(assert
 (>= a 0.0))
(assert
 (>= b 0.0))
(assert
 (<= (+ a b) 0.0))
(check-sat)
