; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun u () Real)
(declare-fun v () Real)
(assert
 (> a 0.0))
(assert
 (> b a))
(assert
 (= (* u a) 24.0))
(assert
 (= (* v b) 24.0))
(assert
 (= u v))
(check-sat)
