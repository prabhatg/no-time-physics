; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (let ((?x74 (+ (^ (- (* 3.0 x) (* 4.0 y)) 2.0) (^ (+ (* 4.0 x) (* 3.0 y)) 2.0))))
(and (distinct ?x74 (* 25.0 (+ (* x x) (* y y)))) true)))
(check-sat)
