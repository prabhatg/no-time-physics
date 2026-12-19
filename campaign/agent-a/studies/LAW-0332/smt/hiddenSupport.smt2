; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun s () Real)
(assert
 (= k (- 1.0)))
(assert
 (= s 2.0))
(assert
 (> (+ k s) 0.0))
(check-sat)
