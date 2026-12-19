; benchmark generated from python API
(set-info :status unknown)
(declare-fun a () Real)
(declare-fun b () Real)
(declare-fun p () Real)
(declare-fun q () Real)
(assert
 (> a 0.0))
(assert
 (> b 0.0))
(assert
 (> p 0.0))
(assert
 (> q 0.0))
(assert
 (> (* (* (^ (+ p q) 2.0) a) b) (* (+ (* p a) (* q b)) (+ (* p b) (* q a)))))
(check-sat)
