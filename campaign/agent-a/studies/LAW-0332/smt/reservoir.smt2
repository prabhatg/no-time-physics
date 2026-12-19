; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> a 0.0))
(assert
 (< b 0.0))
(assert
 (>= (+ a b) 0.0))
(assert
 (= b (- 1.0)))
(assert
 (= a 2.0))
(check-sat)
