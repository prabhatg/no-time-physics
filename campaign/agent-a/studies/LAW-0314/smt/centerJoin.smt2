; benchmark generated from python API
(set-info :status unknown)
(declare-fun m () Int)
(declare-fun i () Int)
(declare-fun j () Int)
(assert
 (and (distinct (mod (- (+ (- i j) j) m) 3) (mod (- i m) 3)) true))
(check-sat)
