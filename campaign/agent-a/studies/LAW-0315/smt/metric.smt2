; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun u () Real)
(declare-fun r () Real)
(declare-fun s () Real)
(assert
 (= t 1.0))
(assert
 (= u 2.0))
(assert
 (= r 4.0))
(assert
 (= s 1.0))
(assert
 (= (* (* t t) r) (* (* u u) s)))
(check-sat)
