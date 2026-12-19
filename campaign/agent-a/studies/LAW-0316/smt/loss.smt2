; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun u () Real)
(declare-fun p () Real)
(declare-fun q () Real)
(assert
 (= t 1.0))
(assert
 (= u 2.0))
(assert
 (= p 4.0))
(assert
 (= q 1.0))
(assert
 (= (* (* t t) p) (* (* u u) q)))
(check-sat)
