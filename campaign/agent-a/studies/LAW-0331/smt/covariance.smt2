; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (> x 0.0))
(assert
 (> y x))
(assert
 (> z y))
(assert
 (let ((?x72 (* x y)))
(let ((?x92 (* ?x72 z)))
(let ((?x80 (* (+ (- (- (* (* x z) z) (* (* y x) z)) ?x92) ?x92) y)))
(and (distinct ?x80 (* (* (* (- z y) x) z) y)) true)))))
(check-sat)
