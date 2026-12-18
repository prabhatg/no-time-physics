; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(assert
 (> a 0.0))
(assert
 (>= b a))
(assert
 (> x 0.0))
(assert
 (>= (* a (- 1.0 (* 3.0 x))) b))
(check-sat)
