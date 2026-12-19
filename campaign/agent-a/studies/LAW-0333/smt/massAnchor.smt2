; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun a () Real)
(assert
 (> k 0.0))
(assert
 (> a 0.0))
(assert
 (= (* (* a k) k) a))
(assert
 (and (distinct k 1.0) true))
(check-sat)
