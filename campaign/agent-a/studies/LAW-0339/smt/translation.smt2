; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun h () Real)
(declare-fun x () Real)
(assert
 (let ((?x56 (+ (* 2.0 (^ (- x (/ (+ h k) 2.0)) 2.0)) (/ (^ (- h k) 2.0) 2.0))))
(and (distinct (+ (^ (- x h) 2.0) (^ (- x k) 2.0)) ?x56) true)))
(check-sat)
