; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun x () Real)
(declare-fun u () Real)
(declare-fun y () Real)
(declare-fun a () Real)
(assert
 (>= t 0.0))
(assert
 (>= u x))
(assert
 (>= x 0.0))
(assert
 (>= u y))
(assert
 (>= y 0.0))
(assert
 (<= a (* (* t x) y)))
(assert
 (> a (* (* t u) u)))
(check-sat)
