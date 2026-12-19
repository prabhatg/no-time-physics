; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(assert
 (let ((?x84 (* 100000000.0 r)))
 (> ?x84 12209.0)))
(assert
 (let ((?x84 (* 100000000.0 r)))
 (< ?x84 12211.0)))
(assert
 (= r 0.0))
(check-sat)
