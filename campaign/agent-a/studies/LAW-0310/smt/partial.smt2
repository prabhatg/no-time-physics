; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun p () Real)
(assert
 (>= a 0.0))
(assert
 (>= b 0.0))
(assert
 (= (+ a b) 1.0))
(assert
 (> p 0.0))
(assert
 (let ((?x111 (* a p)))
 (= ?x111 p)))
(assert
 (> b 0.0))
(check-sat)
