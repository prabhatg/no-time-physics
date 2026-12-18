; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(declare-fun x () Real)
(assert
 (= a b))
(assert
 (< a 0.0))
(assert
 (= (/ 1.0 4.0) x))
(assert
 (> (* a (- 1.0 (* 3.0 x))) b))
(check-sat)
