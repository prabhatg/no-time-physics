; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Real)
(declare-fun r () Real)
(declare-fun a () Real)
(assert
 (= n 12.0))
(assert
 (= r 2.0))
(assert
 (= (* 6.0 r) n))
(assert
 (= (* (* 2.0 a) a) 1.0))
(assert
 (> a 0.0))
(check-sat)
