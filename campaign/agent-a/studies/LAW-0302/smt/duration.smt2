; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= x 1.0))
(assert
 (= y 2.0))
(assert
 (= a 16.0))
(assert
 (= b 1.0))
(assert
 (let ((?x49 (* b (^ y 4.0))))
(let ((?x64 (* a (^ x 4.0))))
(= ?x64 ?x49))))
(check-sat)
