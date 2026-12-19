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
 (let ((?x102 (^ a 4.0)))
 (= x ?x102)))
(assert
 (= y (/ (^ b 4.0) 16.0)))
(assert
 (= x y))
(check-sat)
