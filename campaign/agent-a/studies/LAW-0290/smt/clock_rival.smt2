; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun y () Real)
(declare-fun u () Real)
(declare-fun v () Real)
(assert
 (= x 2.0))
(assert
 (= y 3.0))
(assert
 (let ((?x73 (* 2.0 x)))
 (= u ?x73)))
(assert
 (= (* v 2.0) y))
(assert
 (let ((?x71 (* x y)))
(let ((?x64 (* u v)))
(= ?x64 ?x71))))
(check-sat)
