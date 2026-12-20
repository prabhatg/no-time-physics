; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun c () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= r 1.0))
(assert
 (= (/ 8.0 9.0) c))
(assert
 (= a 4.0))
(assert
 (= (/ 4.0 9.0) b))
(assert
 (= (* (* r c) c) (* (* a b) b)))
(check-sat)
