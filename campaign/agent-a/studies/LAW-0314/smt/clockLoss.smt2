; benchmark generated from python API
(set-info :status unknown)
(declare-fun u () Real)
(declare-fun v () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= u 1.0))
(assert
 (= v 2.0))
(assert
 (= a 1.0))
(assert
 (= (/ 1.0 4.0) b))
(assert
 (= (* (* u u) a) (* (* v v) b)))
(assert
 (and (distinct u v) true))
(check-sat)
