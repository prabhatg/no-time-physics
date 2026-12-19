; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun q () Real)
(declare-fun t () Real)
(assert
 (= p 1.0))
(assert
 (= q 1.0))
(assert
 (= t 2.0))
(assert
 (> t 0.0))
(assert
 (= (* (* p t) (/ q t)) 1.0))
(check-sat)
