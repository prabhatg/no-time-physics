; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Int)
(declare-fun n () Int)
(assert
 (let ((?x18 (* 2 n)))
(let ((?x19 (to_real ?x18)))
(and (distinct (- (- (+ (^ (+ n 1) 2) (to_real b)) ?x19) 1.0) (to_real (+ (* n n) b))) true))))
(check-sat)
