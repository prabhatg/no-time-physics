; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (> x 0.0))
(assert
 (> y 0.0))
(assert
 (let ((?x72 (* x x)))
 (let ((?x33 (* a a)))
 (= ?x33 ?x72))))
(assert
 (let ((?x45 (* y y)))
 (let ((?x51 (* b b)))
 (= ?x51 ?x45))))
(assert
 (= (- (* a b) (* x y)) 0.0))
(check-sat)
