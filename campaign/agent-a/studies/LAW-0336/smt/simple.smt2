; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (= (+ a (* 2.0 b)) 0.0))
(assert
 (and (distinct b 0.0) true))
(assert
 (= (+ (* 2.0 a) (* 3.0 b)) 2.0))
(check-sat)
