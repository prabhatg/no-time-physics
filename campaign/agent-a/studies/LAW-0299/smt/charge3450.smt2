; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Int)
(declare-fun y () Int)
(assert
 (= x 3))
(assert
 (= y 4))
(assert
 (let ((?x40 (+ (* x x) (* y y))))
(and (distinct ?x40 25) true)))
(check-sat)
