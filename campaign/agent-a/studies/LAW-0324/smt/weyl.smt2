; benchmark generated from python API
(set-info :status unknown)
(declare-fun c () Real)
(declare-fun b () Real)
(declare-fun a () Real)
(assert
 (> c 0.0))
(assert
 (> a b))
(assert
 (let ((?x155 (- (* (/ c 6.0) (* 2.0 a)) (* (/ c 6.0) (* 2.0 b)))))
(<= ?x155 0.0)))
(check-sat)
