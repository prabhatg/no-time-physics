; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (let ((?x62 (* 4.0 y)))
 (let ((?x66 (* (/ 1.0 10000.0) x)))
 (= ?x66 ?x62))))
(assert
 (let ((?x62 (* 4.0 y)))
 (let ((?x73 (* (/ 1.0 100.0) a)))
 (= ?x73 ?x62))))
(assert
 (let ((?x65 (* 100.0 a)))
(and (distinct x ?x65) true)))
(check-sat)
