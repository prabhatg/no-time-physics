; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun z () Real)
(declare-fun y () Real)
(assert
 (= (/ 1.0 2.0) x))
(assert
 (= z 1.0))
(assert
 (= y 0.0))
(assert
 (let ((?x37 (+ (+ (* (* 3.0 x) x) (* (* 2.0 x) z)) (* (* 2.0 z) z))))
(= (* 5.0 (^ (+ x z) 2.0)) (* 3.0 (+ ?x37 (* (* 2.0 y) y))))))
(check-sat)
