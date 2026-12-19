; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun z () Real)
(declare-fun u () Real)
(assert
 (= a 0.0))
(assert
 (= b 1.0))
(assert
 (= c 2.0))
(assert
 (= d 3.0))
(assert
 (let ((?x150 (* a a)))
 (= x ?x150)))
(assert
 (let ((?x29 (* b b)))
 (= y ?x29)))
(assert
 (let ((?x110 (* c c)))
 (= z ?x110)))
(assert
 (let ((?x176 (* d d)))
 (= u ?x176)))
(assert
 (and (distinct (* (* (* (- x z) (- y u)) (- a d)) (- b c)) (* (* (* (- x u) (- y z)) (- a c)) (- b d))) true))
(check-sat)
