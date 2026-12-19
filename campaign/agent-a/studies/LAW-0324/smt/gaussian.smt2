; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> x 0.0))
(assert
 (>= y 0.0))
(assert
 (let ((?x40 (/ 1.0 (+ 1.0 (* x y)))))
(and (distinct (* (/ 1.0 x) (/ 1.0 (+ (/ 1.0 x) y))) ?x40) true)))
(check-sat)
