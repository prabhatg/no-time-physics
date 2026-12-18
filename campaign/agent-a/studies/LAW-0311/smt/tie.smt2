; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun a () Real)
(assert
 (= p 64.0))
(assert
 (> a 0.0))
(assert
 (= (* (* 5.0 a) a) 1.0))
(assert
 (< (/ 11.0 25.0) a))
(check-sat)
