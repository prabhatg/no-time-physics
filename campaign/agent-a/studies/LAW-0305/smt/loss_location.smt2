; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun t () Real)
(declare-fun u () Real)
(declare-fun d () Real)
(assert
 (= k 4.0))
(assert
 (= (* (* 25.0 k) t) 1.0))
(assert
 (= (* 25.0 u) 1.0))
(assert
 (= (* (* 2.0 k) (- 2.0 d)) 3.0))
(assert
 (and (distinct t u) true))
(check-sat)
