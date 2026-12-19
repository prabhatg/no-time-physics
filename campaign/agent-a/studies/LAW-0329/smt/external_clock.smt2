; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun a () Real)
(assert
 (> x 0.0))
(assert
 (> a 0.0))
(assert
 (= (* x a) (* (* x 2.0) a)))
(check-sat)
