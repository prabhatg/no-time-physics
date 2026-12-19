; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun x () Real)
(declare-fun y () Real)
(assert
 (= a 1.0))
(assert
 (= b 2.0))
(assert
 (let ((?x76 (* x a)))
 (= ?x76 1.0)))
(assert
 (let ((?x67 (* y b)))
 (= ?x67 1.0)))
(assert
 (> (* (+ x y) (+ a b)) 4.0))
(check-sat)
