; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(assert
 (= x (/ 1.0 2.0)))
(assert
 (= (/ 1.0 6.0) y))
(assert
 (= (/ 1.0 12.0) z))
(assert
 (let ((?x48 (/ (* 24.0 (+ (* (* 2.0 x) z) (* (* 2.0 y) y))) 8.0)))
(and (distinct (/ 5.0 12.0) ?x48) true)))
(check-sat)
