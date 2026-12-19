; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun b () Real)
(declare-fun d () Real)
(assert
 (= b (* 2.0 k)))
(assert
 (> k 0.0))
(assert
 (> d k))
(assert
 (= d 1.0))
(assert
 (< (- k b) 0.0))
(assert
 (> (- d (/ b 2.0)) 0.0))
(check-sat)
