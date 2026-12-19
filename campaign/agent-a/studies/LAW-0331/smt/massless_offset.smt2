; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun d () Real)
(declare-fun k () Real)
(assert
 (< b 0.0))
(assert
 (> d 0.0))
(assert
 (< k 0.0))
(assert
 (> (- k b) 0.0))
(assert
 (= k (- 1.0)))
(check-sat)
