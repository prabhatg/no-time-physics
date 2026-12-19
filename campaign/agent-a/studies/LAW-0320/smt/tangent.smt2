; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun w () Real)
(declare-fun y () Real)
(assert
 (> z 0.0))
(assert
 (let ((?x54 (* w w)))
(let ((?x93 (+ (- (* (* (* z z) y) y) (* (* (* 2.0 w) y) z)) ?x54)))
(and (distinct ?x93 (^ (- (* z y) w) 2.0)) true))))
(check-sat)
