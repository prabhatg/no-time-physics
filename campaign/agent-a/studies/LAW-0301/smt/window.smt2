; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun c () Real)
(assert
 (>= a 0.0))
(assert
 (<= a 36.0))
(assert
 (>= b 1000000.0))
(assert
 (>= c 0.0))
(assert
 (let ((?x51 (* c (^ b 2.0))))
 (<= ?x51 (* a 379236676.0))))
(assert
 (< (/ 7.0 500.0) c))
(check-sat)
