; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Int)
(declare-fun l () Int)
(declare-fun j () Int)
(declare-fun n () Int)
(assert
 (and (distinct (- (+ (- (+ n j) r) l) (+ n j)) (- l r)) true))
(check-sat)
