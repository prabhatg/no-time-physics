; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun a () Real)
(assert
 (= (/ 5.0 2.0) x))
(assert
 (= a 1.0))
(assert
 (< (- 1.0 (* (* a a) x)) 0.0))
(check-sat)
