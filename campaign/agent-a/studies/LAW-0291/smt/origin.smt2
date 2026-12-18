; benchmark generated from python API
(set-info :status unknown)
(declare-fun e () Real)
(declare-fun f () Real)
(declare-fun c () Real)
(assert
 (= (/ 4.0 3.0) e))
(assert
 (= (/ 2.0 3.0) f))
(assert
 (= (* c 3.0) (- 1.0)))
(assert
 (= (+ e c) 1.0))
(assert
 (= (- f c) 1.0))
(check-sat)
