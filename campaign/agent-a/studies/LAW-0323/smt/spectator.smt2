; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= (/ 4.0 5.0) x))
(assert
 (= (/ 5.0 6.0) y))
(assert
 (and (distinct x y) true))
(assert
 (let ((?x34 (* x y)))
(= (/ 2.0 3.0) ?x34)))
(check-sat)
