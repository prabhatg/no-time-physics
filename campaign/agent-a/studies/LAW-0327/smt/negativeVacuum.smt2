; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun x () Real)
(assert
 (= a (- 2.0)))
(assert
 (= (+ x (* a x)) 1.0))
(assert
 (< x 0.0))
(check-sat)
