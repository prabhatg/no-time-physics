; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun g () Real)
(assert
 (= (/ 3.0 4.0) a))
(assert
 (= (/ 9.0 10.0) b))
(assert
 (= (* g a) 1.0))
(assert
 (= (* g b) 1.0))
(check-sat)
