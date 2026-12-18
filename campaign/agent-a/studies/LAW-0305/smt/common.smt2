; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(declare-fun x () Real)
(assert
 (= a 2.0))
(assert
 (= b 2.0))
(assert
 (= c 1.0))
(assert
 (= d 1.0))
(assert
 (= x 1.0))
(assert
 (let ((?x55 (* c d)))
(let ((?x54 (* x x)))
(<= ?x54 ?x55))))
(check-sat)
