; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (let ((?x108 (* 10000.0 x)))
 (>= ?x108 80.0)))
(assert
 (let ((?x108 (* 10000.0 x)))
 (<= ?x108 192.0)))
(assert
 (= (* 4.0 x) 1.0))
(check-sat)
