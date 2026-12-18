; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= (+ (* x x) (* y y)) 1.0))
(assert
 (let ((?x103 (+ (^ (+ (- x y) 1.0) 2.0) (^ (- (+ x y) 1.0) 2.0))))
 (= ?x103 4.0)))
(assert
 (and (distinct y 0.0) true))
(check-sat)
