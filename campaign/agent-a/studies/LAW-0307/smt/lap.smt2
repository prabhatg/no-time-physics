; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(declare-fun i () Int)
(declare-fun j () Int)
(assert
 (= n (- 1)))
(assert
 (>= i 0))
(assert
 (<= i 1))
(assert
 (>= j 0))
(assert
 (<= j 1))
(assert
 (and (distinct (+ (+ (+ (+ n i) j) (- 1 j)) (- 1 i)) 1) true))
(check-sat)
