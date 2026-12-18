; benchmark generated from python API
(set-info :status unknown)
(declare-fun g () Real)
(declare-fun t () Real)
(declare-fun h () Real)
(declare-fun s () Real)
(assert
 (> g 0.0))
(assert
 (> t 0.0))
(assert
 (= (* g t) (/ 1.0 25.0)))
(assert
 (> h g))
(assert
 (> s 0.0))
(assert
 (= (* h s) (/ 1.0 25.0)))
(check-sat)
