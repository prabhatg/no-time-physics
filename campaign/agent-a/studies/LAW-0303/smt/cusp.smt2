; benchmark generated from python API
(set-info :status unknown)
(declare-fun x () Real)
(declare-fun c () Real)
(declare-fun b () Real)
(assert
 (> x 0.0))
(assert
 (let ((?x44 (* b x)))
 (< ?x44 c)))
(assert
 (let ((?x48 (/ c x)))
(<= ?x48 b)))
(check-sat)
