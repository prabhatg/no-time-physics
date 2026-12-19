; benchmark generated from python API
(set-info :status unknown)
(declare-fun k () Real)
(declare-fun s () Real)
(assert
 (>= k 0.0))
(assert
 (<= k 1.0))
(assert
 (>= s 0.0))
(assert
 (<= s 1.0))
(assert
 (let ((?x1770 (* k s)))
(> ?x1770 k)))
(check-sat)
