; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(assert
 (= a 4.0))
(assert
 (= b 2.0))
(assert
 (> x 0.0))
(assert
 (> (* (- a b) x) 10.0))
(check-sat)
