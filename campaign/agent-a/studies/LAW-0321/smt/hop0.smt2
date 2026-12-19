; benchmark generated from python API
(set-info :status unknown)
(declare-fun j () Int)
(declare-fun i () Int)
(assert
 (and (>= (- i j) 0) (<= (- i j) 1)))
(assert
 (and (>= (- (+ i 1) j) 0) (<= (- (+ i 1) j) 1)))
(assert
 (= j 0))
(check-sat)
