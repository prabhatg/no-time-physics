; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun a () Real)
(assert
 (= (/ 1.0 4.0) u))
(assert
 (= a (- 1.0)))
(assert
 (> (* (* 48.0 u) (- (* a (- 1.0 (* 3.0 u))) a)) 1.0))
(check-sat)
