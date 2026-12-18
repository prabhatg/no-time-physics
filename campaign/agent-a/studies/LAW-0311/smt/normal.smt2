; benchmark generated from python API
(set-info :status unknown)
(declare-fun z () Real)
(declare-fun y () Real)
(declare-fun x () Real)
(assert
 (= (+ (+ (* x x) (* y y)) (* z z)) 1.0))
(assert
 (let ((?x63 (* z z)))
 (= ?x63 1.0)))
(assert
 (let ((?x30 (+ (+ (* (* 3.0 x) x) (* (* 2.0 x) z)) (* (* 2.0 z) z))))
(>= (* 5.0 (^ (+ x z) 2.0)) (* 3.0 (+ ?x30 (* (* 2.0 y) y))))))
(check-sat)
