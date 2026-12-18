; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun c () Real)
(declare-fun d () Real)
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (= c 2.0))
(assert
 (= d 1.0))
(assert
 (let ((?x76 (* y d)))
(let ((?x82 (* x c)))
(= ?x82 ?x76))))
(check-sat)
