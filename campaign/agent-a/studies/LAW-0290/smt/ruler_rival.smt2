; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun u () Real)
(declare-fun v () Real)
(assert
 (= x 5.0))
(assert
 (= y 7.0))
(assert
 (= (* u 2.0) x))
(assert
 (let ((?x35 (* 2.0 y)))
 (= v ?x35)))
(assert
 (let ((?x127 (* x y)))
(let ((?x50 (* u v)))
(= ?x50 ?x127))))
(check-sat)
