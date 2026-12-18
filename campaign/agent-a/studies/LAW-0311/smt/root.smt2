; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(assert
 (>= z 1.0))
(assert
 (let ((?x29 (* z z)))
(let ((?x63 (+ ?x29 1.0)))
(and (distinct (+ (^ (+ ?x63 z) 2.0) 1.0) (* (+ (+ ?x29 2.0) (* 2.0 z)) ?x63)) true))))
(check-sat)
