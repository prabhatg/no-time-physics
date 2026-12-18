; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun u () Real)
(assert
 (= a 1.0))
(assert
 (= (/ 9.0 10.0) b))
(assert
 (= (/ 1.0 60.0) u))
(assert
 (= (* (* 1200.0 u) (- (* a (- 1.0 (* 3.0 u))) b)) 1.0))
(check-sat)
