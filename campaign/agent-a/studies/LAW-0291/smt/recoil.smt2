; benchmark generated from python API
(set-info :status unknown)
(declare-fun g () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (> g 0.0))
(assert
 (> b 0.0))
(assert
 (= (* g a) 1.0))
(assert
 (= (* g b) 1.0))
(assert
 (and (distinct a b) true))
(check-sat)
