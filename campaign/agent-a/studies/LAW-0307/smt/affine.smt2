; benchmark generated from python API
(set-info :status unknown)
(declare-fun n () Int)
(declare-fun z () Int)
(declare-fun j () Int)
(declare-fun r () Int)
(assert
 (let ((?x71 (* z n)))
(let ((?x89 (- (- (* z (+ (+ n r) j)) (* z (+ n r))) (* z (+ n j)))))
(and (distinct (+ ?x89 ?x71) 0) true))))
(check-sat)
