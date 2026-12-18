; benchmark generated from python API
(set-info :status unknown)
(declare-fun y () Real)
(declare-fun x () Real)
(declare-fun a () Real)
(declare-fun c () Real)
(assert
 (= x y))
(assert
 (= y (/ 1.0 2.0)))
(assert
 (= a (/ 2.0 5.0)))
(assert
 (= c 0.0))
(assert
 (let ((?x16 (* x y)))
 (let ((?x42 (* a a)))
 (<= ?x42 ?x16))))
(assert
 (let ((?x16 (* x y)))
 (let ((?x69 (* c c)))
 (<= ?x69 ?x16))))
(assert
 (and (distinct a c) true))
(check-sat)
