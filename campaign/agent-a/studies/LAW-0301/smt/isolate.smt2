; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= (/ 82809.0 10000.0) a))
(assert
 (>= (/ 5074.0 625.0) b))
(assert
 (>= (/ 4.0 25.0) (- a b)))
(check-sat)
