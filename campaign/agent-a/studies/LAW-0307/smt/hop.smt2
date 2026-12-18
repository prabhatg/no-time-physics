; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Int)
(declare-fun n () Int)
(declare-fun j () Int)
(assert
 (let ((?x64 (^ j 2)))
(let ((?x177 (- (+ (^ (+ n j) 2) (to_real r)) (to_real (* (* 2 j) n)))))
(and (distinct (- ?x177 ?x64) (to_real (+ (* n n) r))) true))))
(check-sat)
