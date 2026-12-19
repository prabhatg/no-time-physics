; benchmark generated from python API
(set-info :status unknown)
(declare-fun d () Real)
(declare-fun r () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= d 1.0))
(assert
 (= r 2.0))
(assert
 (= x 2.0))
(assert
 (= y 1.0))
(assert
 (let ((?x61 (* y r)))
 (= (* x d) ?x61)))
(assert
 (and (distinct x y) true))
(check-sat)
