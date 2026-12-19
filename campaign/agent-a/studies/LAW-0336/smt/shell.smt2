; benchmark generated from python API
(set-info :status unknown)
(declare-fun t () Real)
(declare-fun a () Real)
(declare-fun b () Real)
(assert
 (> t 0.0))
(assert
 (let ((?x177 (* 2.0 a)))
 (> ?x177 t)))
(assert
 (let ((?x77 (* 2.0 b)))
 (> ?x77 t)))
(assert
 (<= (+ a b) t))
(check-sat)
