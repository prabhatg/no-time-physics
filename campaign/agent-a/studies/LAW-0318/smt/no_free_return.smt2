; benchmark generated from python API
(set-info :status unknown)
(declare-fun v () Real)
(declare-fun a () Real)
(assert
 (= v 1.0))
(assert
 (let ((?x170 (* v v)))
(<= ?x170 (* (* 4.0 a) (- 1.0 ?x170)))))
(check-sat)
