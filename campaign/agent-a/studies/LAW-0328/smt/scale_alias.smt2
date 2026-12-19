; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun q () Real)
(declare-fun p () Real)
(assert
 (= x 2.0))
(assert
 (= y 3.0))
(assert
 (= a 4.0))
(assert
 (= b 6.0))
(assert
 (let ((?x42 (* a q)))
 (let ((?x77 (* x p)))
 (= ?x77 ?x42))))
(assert
 (> p 0.0))
(assert
 (let ((?x158 (* b q)))
(let ((?x63 (* y p)))
(= ?x63 ?x158))))
(check-sat)
