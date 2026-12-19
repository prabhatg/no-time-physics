; benchmark generated from python API
(set-info :status unknown)
(declare-fun j () Int)
(declare-fun i () Int)
(assert
 (and (>= (- i j) (- 1)) (<= (- i j) 0)))
(assert
 (and (>= (- (+ i 1) j) (- 1)) (<= (- (+ i 1) j) 0)))
(assert
 (= j 0))
(check-sat)
