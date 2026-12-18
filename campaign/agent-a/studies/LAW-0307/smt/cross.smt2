; benchmark generated from python API
(set-info :status unknown)
(declare-fun j () Int)
(declare-fun r () Int)
(declare-fun n () Int)
(assert
 (let ((?x74 (^ n 2)))
(let ((?x76 (- (- (^ (+ (+ n r) j) 2) (^ (+ n r) 2)) (^ (+ n j) 2))))
(and (distinct (+ ?x76 ?x74) (to_real (* (* 2 r) j))) true))))
(check-sat)
