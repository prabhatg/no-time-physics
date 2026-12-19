; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun w () Real)
(declare-fun v () Real)
(assert
 (let ((?x110 (- (* (+ v w) (+ (* (* v x) x) (* (* w y) y))) (^ (+ (* v x) (* w y)) 2.0))))
(and (distinct ?x110 (* (* v w) (^ (- x y) 2.0))) true)))
(check-sat)
