; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun r () Real)
(assert
 (= (+ (* r r) (* t t)) 1.0))
(assert
 (let ((?x1101 (* t t)))
(let ((?x722 (+ (+ (+ (^ (+ 1.0 r) 2.0) ?x1101) (^ (- 1.0 r) 2.0)) ?x1101)))
(and (distinct ?x722 4.0) true))))
(check-sat)
