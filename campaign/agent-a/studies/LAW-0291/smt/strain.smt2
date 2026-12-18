; benchmark generated from python API
(set-info :status unknown)
(declare-fun g () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= g 1.0))
(assert
 (= (/ 3.0 4.0) x))
(assert
 (= (/ 9.0 10.0) y))
(assert
 (let ((?x27 (* g y)))
(let ((?x82 (* g x)))
(= ?x82 ?x27))))
(check-sat)
