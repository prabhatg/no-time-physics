; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= (/ 1.0 2.0) a))
(assert
 (= (/ 1.0 2.0) b))
(assert
 (= (+ a b) 1.0))
(assert
 (> (/ 1.0 2.0) (+ (/ a 2.0) (/ b 5.0))))
(check-sat)
