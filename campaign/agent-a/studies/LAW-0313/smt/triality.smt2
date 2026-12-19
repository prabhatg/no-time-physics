; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(assert
 (or (and (distinct (mod (- i i) 3) 0) true) (and (distinct (mod (* 2 i) 3) (mod (- i) 3)) true)))
(check-sat)
