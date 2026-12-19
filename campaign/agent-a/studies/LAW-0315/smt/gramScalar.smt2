; benchmark generated from python API
(set-info :status unknown)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (< (+ (+ 1.0 (* a a)) (* b b)) 1.0))
(check-sat)
