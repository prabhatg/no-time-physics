; benchmark generated from python API
(set-info :status unknown)
(declare-fun i () Int)
(declare-fun l () Int)
(declare-fun j () Int)
(assert
 (and (distinct (mod (- (+ (- j i) l) j) 3) (mod (- l i) 3)) true))
(check-sat)
