; benchmark generated from python API
(set-info :status unknown)
(declare-fun g () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (> g 0.0))
(assert
 (= a (* g b)))
(assert
 (> b 0.0))
(assert
 (= a 0.0))
(check-sat)
