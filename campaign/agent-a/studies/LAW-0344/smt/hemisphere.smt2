; benchmark generated from python API
(set-info :status unknown)
(declare-fun p () Real)
(declare-fun v () Real)
(assert
 (let ((?x139 (* 2.0 p)))
 (= ?x139 1.0)))
(assert
 (let ((?x139 (* 2.0 p)))
 (= ?x139 (+ 1.0 v))))
(assert
 (> v 0.0))
(check-sat)
