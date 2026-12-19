; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun k () Real)
(assert
 (>= a 0.0))
(assert
 (>= c 0.0))
(assert
 (let ((?x29 (* b b)))
 (let ((?x28 (* a c)))
 (>= ?x28 ?x29))))
(assert
 (= a 1.0))
(assert
 (= b 1.0))
(assert
 (= c k))
(assert
 (= k 1.0))
(check-sat)
