; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(assert
 (>= a 0.0))
(assert
 (>= c 0.0))
(assert
 (let ((?x29 (* b b)))
 (let ((?x28 (* a c)))
 (>= ?x28 ?x29))))
(assert
 (= (* 3.0 a) 4.0))
(assert
 (= (* 3.0 b) 2.0))
(assert
 (= (* 3.0 c) 1.0))
(check-sat)
