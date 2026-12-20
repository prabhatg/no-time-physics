; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun t () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= r 1.0))
(assert
 (= t 0.0))
(assert
 (= x 1.0))
(assert
 (= y 0.0))
(assert
 (let ((?x118 (+ (/ (* x (+ 1.0 t)) 2.0) (/ (* y (- 1.0 t)) 2.0))))
(and (distinct ?x118 r) true)))
(check-sat)
