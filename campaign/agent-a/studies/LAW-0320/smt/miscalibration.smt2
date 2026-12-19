; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (= a 1.0))
(assert
 (= (/ 11.0 10.0) b))
(assert
 (let ((?x66 (* b b)))
(= (* (* (/ 121.0 100.0) a) a) ?x66)))
(check-sat)
