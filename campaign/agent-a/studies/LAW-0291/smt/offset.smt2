; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun d () Real)
(assert
 (= (/ (* 3.0 a) 4.0) 1.0))
(assert
 (= (/ (* 9.0 b) 10.0) 1.0))
(assert
 (= (+ (/ (+ a b) 2.0) d) 1.0))
(assert
 (= (* 9.0 d) (- 2.0)))
(check-sat)
