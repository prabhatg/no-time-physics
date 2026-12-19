; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (let ((?x11960 (* y y)))
 (let ((?x5498 (* x x)))
 (let ((?x4152 (+ ?x5498 ?x11960)))
 (= ?x4152 1.0)))))
(assert
 (and (distinct (- (+ (* x x) (* y y)) 1.0) 0.0) true))
(check-sat)
