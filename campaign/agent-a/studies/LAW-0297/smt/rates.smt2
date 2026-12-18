; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (let ((?x131 (* x y)))
(= (* (* 2.0 x) (/ y 2.0)) ?x131)))
(check-sat)
