; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (and (distinct x y) true))
(assert
 (let ((?x72 (* y y)))
(= (* (* x x) 4.0) ?x72)))
(check-sat)
