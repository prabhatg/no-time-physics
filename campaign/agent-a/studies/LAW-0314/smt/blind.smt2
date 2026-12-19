; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(assert
 (and (distinct (mod (- i i) 3) 0) true))
(check-sat)
