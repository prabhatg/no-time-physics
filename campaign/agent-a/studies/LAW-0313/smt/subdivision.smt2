; benchmark generated from python API
(set-info :status unknown)
(declare-fun l () Int)
(declare-fun i () Int)
(declare-fun j () Int)
(assert
 (and (distinct (mod (+ (- i j) (- j l)) 3) (mod (- i l) 3)) true))
(check-sat)
