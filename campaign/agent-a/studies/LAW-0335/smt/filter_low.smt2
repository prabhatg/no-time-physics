; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(assert
 (let ((?x48 (* 10000000.0 x)))
 (> ?x48 10005213.0)))
(assert
 (let ((?x48 (* 10000000.0 x)))
 (< ?x48 10005214.0)))
(assert
 (<= (- (* 4.0 x) (* 3.0 x)) 1.0))
(check-sat)
