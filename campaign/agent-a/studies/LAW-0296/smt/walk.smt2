; benchmark generated from python API
(set-info :status unknown)
(declare-fun r () Real)
(declare-fun h () Real)
(declare-fun n () Real)
(assert
 (let ((?x134 (* 6.0 r)))
 (>= h ?x134)))
(assert
 (>= n h))
(assert
 (let ((?x134 (* 6.0 r)))
(> ?x134 n)))
(check-sat)
