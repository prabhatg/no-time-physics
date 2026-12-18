; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun a () Real)
(assert
 (> u 0.0))
(assert
 (> a 0.0))
(assert
 (>= (* u (- (* a (- 1.0 (* 3.0 u))) a)) 0.0))
(check-sat)
