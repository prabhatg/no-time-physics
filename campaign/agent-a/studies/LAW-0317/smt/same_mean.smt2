; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(declare-fun j () Int)
(assert
 (>= i 0))
(assert
 (>= j 0))
(assert
 (= (+ i j) 4))
(assert
 (and (distinct i 2) true))
(assert
 (and (distinct j 2) true))
(check-sat)
