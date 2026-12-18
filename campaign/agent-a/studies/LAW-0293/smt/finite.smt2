; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> u 0.0))
(assert
 (>= (/ 1.0 4.0) u))
(assert
 (= a 1.0))
(assert
 (= (/ 9.0 10.0) b))
(assert
 (> (* (* 1200.0 u) (- (* a (- 1.0 (* 3.0 u))) b)) 1.0))
(check-sat)
