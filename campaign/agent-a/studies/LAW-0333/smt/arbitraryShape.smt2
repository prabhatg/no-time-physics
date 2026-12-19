; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (= a 1.0))
(assert
 (= b 3.0))
(assert
 (= c 3.0))
(assert
 (= d 1.0))
(assert
 (= (+ a b) (+ c d)))
(assert
 (let ((?x138 (* b d)))
 (let ((?x135 (* a c)))
 (= ?x135 ?x138))))
(assert
 (and (distinct a c) true))
(check-sat)
